# asher577/bsf-qwen3-8b-l24

## Resumen

BSF (block-sparse featurizer) es un diccionario disperso entrenado sobre el flujo residual de la capa 24 de Qwen3-8B. A diferencia de un SAE (sparse autoencoder) convencional, cuyos átomos son direcciones individuales de 4096 dimensiones, este featurizer descompone la activación en 2.048 bloques de 64 dimensiones cada uno, de forma que cada token activa sus 16 bloques principales con un código firmado de 64 componentes por bloque. Lo desarrolla el usuario asher577 y se publica bajo licencia Apache 2.0.

El modelo no es un generador de texto: es una herramienta de interpretabilidad mecanicista. Su función es traducir activaciones internas de Qwen3-8B en representaciones dispersas y legibles, y es el diccionario que consume el modelo complementario Subspace NLA del mismo autor. Resulta relevante para investigadores que necesitan analizar qué representa el flujo residual de un LLM de 8B en un punto concreto de su profundidad, con una estructura de subespacios que captura direcciones correlacionadas mejor que un diccionario de átomos aislados.

El checkpoint ocupa 4,3 GB e incluye el state dict completo (encoder, decoder, sesgo del decoder, estructura de bloques, `act_scale` y sesgo de selección) junto con la configuración de entrenamiento. La dimensión de entrada es 4096, correspondiente a `hidden_states[25]` en la numeración de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAE block-sparse (diccionario disperso sobre subespacios de 64 dimensiones) |
| Parametros totales | no disponible (2.048 bloques x 64 dimensiones; decoder de 4096 x 64 por bloque) |
| Parametros activos | 16 bloques por token (top-16 de 2.048) |
| Longitud de contexto | no aplica (herramienta de interpretabilidad, no generativa) |
| Tipos de cuantizacion | no disponible (pesos en `ae.pt`, sin variantes GGUF) |
| Idiomas soportados | no aplica (opera sobre activaciones, no sobre texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `ae.pt` (state dict de PyTorch) y `config.json` |
| Dimension de entrada | 4096 (`hidden_states[25]` de Qwen3-8B) |
| Numero de bloques | 2.048 |
| Dimension por bloque | 64 |
| Top-k por token | 16 |
| Bloques en uso | 1.927 de 2.048 |
| Factor de escala (`act_scale`) | 262,59 |

## Arquitectura y entrenamiento

El featurizer sigue un esquema de autoencoder disperso con estructura de bloques. La entrada es la activación del flujo residual a la salida de la capa 24 de Qwen3-8B, dividida por `act_scale` (262,59). Cada bloque `g` produce un código `z_g` mediante una codificación lineal de la entrada centrada (`x / act_scale - b_dec`). Se conservan los 16 bloques con mayor `|z_g| + tau_g`, donde `tau_g` es un sesgo de selección aprendido por bloque que altera qué bloques se eligen, no el valor de sus códigos. La reconstrucción es `x_hat = act_scale * (b_dec + sum_g D_g z_g)`, con `D_g` el decoder de 4096 x 64 del bloque.

El entrenamiento usó aproximadamente 100 millones de tokens de FineFineWeb durante 50.000 pasos, con tasa de aprendizaje 5e-5 y pérdida MSE simple. Se añadió ruido gaussiano de 0,1 veces la desviación estándar de la entrada al encoder (objetivo de denoising). Un controlador de zona muerta ajusta `tau_g` para penalizar bloques que se activan en más del 50% de los tokens y reforzar los que lo hacen en menos de 1 de cada 10.000. El ajuste alcanza una FVE (fracción de varianza explicada) de aproximadamente 0,85 por token y 0,95 agrupada, cifra esta última dominada por unos pocos tokens de norma alta.

## Capacidades

- Descomposición de activaciones: convierte una activación de 4096 dimensiones en una lista de bloques activos con coeficiente y contribución (`act_scale * D_g z_g`), ordenados de mayor a menor.
- Interpretabilidad mecanicista: permite identificar qué subespacios del flujo residual se activan ante un token dado.
- Integración con Subspace NLA: es el diccionario que lee el modelo `asher577/subspace-nla-qwen3-8b`.
- Extracción programática: la función `extract_components` devuelve, por token, los bloques con su coeficiente y contribución.
- Cobertura de bloques: 1.927 de los 2.048 bloques están en uso tras el entrenamiento.
- No genera texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso: es una herramienta de análisis, no un modelo de lenguaje.

## Casos de uso

- Análisis de representaciones internas: dado un corpus de activaciones de la capa 24 de Qwen3-8B, el featurizer devuelve para cada token los 16 bloques activos, lo que permite estudiar qué subespacios codifican conceptos concretos y comparar su comportamiento entre dominios.
- Auditoría de sesgos: al examinar qué bloques se activan sistemáticamente ante tokens de determinados grupos demográficos o temáticas, se pueden localizar direcciones del espacio residual asociadas a sesgos y cuantificar su magnitud.
- Detección de circuitos: combinando los bloques activos con el grafo de atención de Qwen3-8B, se pueden trazar cadenas de activación entre capas y localizar circuitos responsables de una predicción.
- Investigación en safety: el featurizer permite monitorizar activaciones anómalas (bloques con coeficientes extremos) que podrían correlacionar con comportamientos no deseados, como base para clasificadores de activaciones.
- Desarrollo de herramientas de interpretabilidad: sirve como componente de pipelines que alimentan visualizaciones o dashboards de activaciones, dado su formato de salida estructurado (bloque, coeficiente, contribución).
- Reproducción de experimentos: al publicarse el state dict y la configuración de entrenamiento (100M tokens, 50.000 pasos, hiperparámetros), otros grupos pueden replicar el entrenamiento sobre otras capas o modelos y comparar resultados.
- Fine-tuning de clasificadores sobre features: los códigos dispersos de 16 x 64 dimensiones pueden usarse como representación de entrada para sondas lineales en tareas de clasificación, reduciendo la dimensionalidad frente a los 4096 originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de reconstrucción:

| Metrica | Valor |
|---|---|
| FVE por token | ~0,85 |
| FVE agrupada | ~0,95 |
| Bloques en uso | 1.927 / 2.048 |
| Top-k por token | 16 |
| Tokens de entrenamiento | ~100M (FineFineWeb) |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 4,3 GB; en inferencia hay que sumar la activación de Qwen3-8B (los 4096 valores por token) y el decoder completo, por lo que se recomienda al menos 8-10 GB de VRAM para trabajar con lotes pequeños.
- GPU recomendadas: cualquier GPU con 8 GB o más, como RTX 3070/3080/4070/4080/4090, A10, L4, A100 o H100. Para procesar corpus grandes en paralelo conviene A100/H100.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB en adelante, siempre que se procesen las activaciones en lotes moderados.
- Opciones de despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo. Se carga con el paquete `nla` del repositorio del autor (`pip install -e . einops`) y se ejecuta en PyTorch.
- Latencia y throughput: no disponible. Depende del tamaño del lote y de la GPU; el coste dominante suele ser la extracción de activaciones de Qwen3-8B, no el featurizer en sí.

## Comparativa con modelos similares

| Modelo | Tipo | Atomos | Dimension | Modelo base | Licencia |
|---|---|---|---|---|---|
| BSF Qwen3-8B L24 (este) | SAE block-sparse | 2.048 bloques | 64 por bloque | Qwen3-8B, capa 24 | Apache 2.0 |
| Subspace NLA Qwen3-8B | Modelo de lenguaje de activaciones | no disponible | no disponible | Qwen3-8B | no disponible |
| SAE convencional sobre LLM | SAE de direcciones | variable (miles) | 1 por atomo | variable | variable |

No se dispone de datos de benchmarks comparativos con otros featurizers en la informacion proporcionada. La comparación con un SAE convencional es estructural: el BSF agrupa 64 dimensiones por átomo, lo que permite capturar subespacios correlacionados a costa de una resolución menor por dirección individual.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts ni soporta tool calling. Cualquier uso como generador es un error de categoría.
- Sesgo de los datos: entrenado sobre FineFineWeb, hereda los sesgos de ese corpus; los bloques aprendidos reflejan la distribución de ese dataset y pueden no generalizar a otros dominios.
- FVE por token de 0,85: aproximadamente el 15% de la varianza por token no se reconstruye, por lo que el análisis de bloques es una aproximación, no una descomposición exacta.
- FVE agrupada de 0,95 dominada por tokens de norma alta: la métrica agregada puede sobreestimar la calidad en tokens típicos; conviene evaluar por token.
- 121 bloques muertos: 121 de los 2.048 bloques no se usan, lo que reduce la cobertura efectiva del diccionario.
- Dependencia de la capa y del modelo: solo es válido para la capa 24 de Qwen3-8B; no se puede aplicar a otras capas, otros modelos ni otras versiones sin reentrenar.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-8B tiene su propia licencia que debe verificarse por separado.
- Requiere el paquete `nla` del autor: el código de carga no está incluido en el repo de pesos, lo que añade una dependencia externa para producción.
- Riesgo de interpretación errónea: los bloques activos no son necesariamente "conceptos" humanamente interpretables; requieren validación empírica antes de extraer conclusiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/asher577/bsf-qwen3-8b-l24
- Modelo complementario Subspace NLA: https://huggingface.co/asher577/subspace-nla-qwen3-8b
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
