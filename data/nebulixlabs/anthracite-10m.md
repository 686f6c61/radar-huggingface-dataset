# Nebulixlabs/Anthracite-10M

## Resumen

Anthracite-10M es un modelo de lenguaje causal de tipo decoder-only desarrollado por Nebulixlabs, publicado en Hugging Face bajo licencia Apache 2.0. Con 12.018.116 parámetros totales, se posiciona en la categoría de modelos extremadamente pequeños (tiny LLM / SLM) y esta disenado como banco de pruebas para investigacion en adaptadores modulares y modelos de lenguaje de bajo coste. Su arquitectura combina un nucleo decoder de unos 10 millones de parametros con bancos de adaptadores residuales de bajo rango denominados Freeze, que suman casi 2 millones de parametros adicionales y pueden activarse, desactivarse o entrenarse de forma independiente sin modificar los pesos del backbone.

El modelo ha sido entrenado desde cero sobre aproximadamente 330,9 millones de tokens acumulados en cuatro etapas (pretraining, SFT de habilidades, SFT de matematicas y QA, y un piloto de slices de conocimiento). Su ventana de contexto es de solo 128 tokens, lo que lo limita a tareas muy locales, y su unico idioma declarado es el ingles. El checkpoint ocupa aproximadamente 48 MB en float32, lo que lo hace apto para ejecucion en CPU y en entornos de recursos muy limitados.

Su relevancia actual reside en su caracter experimental: permite estudiar a escala minima conceptos como capacidad de adaptadores, activacion selectiva de conocimiento por topicos y especializacion de memoria sin requerir infraestructura de GPU. No es un asistente de proposito general ni compite en benchmarks con modelos de decenas de miles de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con adaptadores residuales de bajo rango (Freeze) |
| Parametros totales | 12.018.116 (10.034.116 nucleo + 1.984.000 Freeze) |
| Parametros activos | no disponible (no es MoE; 8 slices Freeze progresivos activos y 6 de 8 slices KB activos) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (checkpoint publicado en float32) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura: 4 capas, `d_model` 320, 5 cabezas de atencion (dimension de cabeza 64), `d_ff` 816, vocabulario del modelo 16.418 (tokenizer 16.384 + 34 slots reservados), RoPE como codificacion posicional, Pre-RMSNorm y QK-RMSNorm, MLP SwiGLU, value residual con puerta aprendida, convolucion causal corta de profundidad con kernel 4 sobre la entrada de atencion, embeddings y LM head atados, dropout 0.0, precision float32.

## Arquitectura y entrenamiento

Anthracite-10M es un transformer causal decoder-only de 4 capas con normalizacion RMSNorm previa a cada bloque y adicionalmente QK-RMSNorm, activacion SwiGLU en el MLP y RoPE para posiciones. Incluye dos innovaciones destacables en el bloque: una mezcla de valores residuales (los valores de la capa 0 se inyectan en capas posteriores mediante una puerta aprendida) y una convolucion causal corta de profundidad con kernel de tamano 4 aplicada sobre la entrada de la atencion, que anade un sesgo de corto alcance local sin sustituir a la atencion.

El mecanismo Freeze cuelga de cada bloque transformer como una suma de adaptadores residuales de bajo rango: `x = x + Σ_k (x · A_kᵀ) · B_kᵀ` para cada slice activo k. Existen dos bancos: los Progressive Freeze (8 slices de rango 48, todos activos en el checkpoint publicado, introducidos progresivamente durante el pretraining) y los Knowledge-Bank Freeze (8 slices con rangos [49, 49, 49, 49, 49, 49, 49, 48], de los cuales 6 estan activos: ciencia, India, geografia, historia, matematicas y seguridad; los slices de general y reserva se mantienen en el checkpoint sin entrenar ni activar).

El entrenamiento se organizo en cuatro etapas: pretraining desde cero sobre 300.000.000 tokens de texto educativo web general, matematicas, codigo, relatos, razonamiento sintetico y ejemplos in-context; SFT de habilidades sobre 10.624.220 tokens para seguimiento de instrucciones, cadenas de calculo aritmetico y formatos de codigo ejecutable; SFT de matematicas y QA sobre 17.700.524 tokens con aritmetica con digitos espaciados, problemas verbales y QA dirigida; y un piloto de slices de conocimiento con 2.611.200 tokens para los seis slices KB activos. El acumulado asciende a 330.935.944 tokens, incluyendo replay y ventanas repetidas.

## Capacidades

- Generacion de texto autoregresiva en ingles a nivel de secuencia muy corta (ventana maxima de 128 tokens).
- Seguimiento basico de instrucciones tras la etapa de SFT de habilidades.
- Aritmetica elemental y cadenas de calculo tipo scratchpad en el formato visto durante el SFT de matematicas.
- Generacion de fragmentos de codigo en formatos ejecutables vistos durante el entrenamiento.
- Respuesta a QA dirigida sobre los dominios cubiertos por los knowledge-bank slices activos: ciencia, India, geografia, historia, matematicas y seguridad.
- Capacidad modular de activar o desactivar slices Freeze individualmente para cambiar el comportamiento o aislar conocimiento por topicos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no, solo ingles.
- Capacidades especiales: modo de razonamiento explicito, vision o audio: no disponible.

## Casos de uso

- Investigacion en adaptadores modulares: el aislamiento de los slices Freeze permite experimentar con activacion selectiva, combinacion de slices y transferencia de conocimiento sin reentrenar el backbone de 10M.
- Analisis de capacidad a escala minima: util para estudiar como escala la capacidad de almacenamiento de conocimiento en adaptadores de bajo rango en el rango de 10-12 millones de parametros.
- Demostraciones educativas de arquitecturas transformer: el modelo es lo bastante pequeno para inspeccionar pesos y activaciones en CPU y en un portatil, con un checkpoint de ~48 MB.
- Pruebas de inferencia en CPU y microcontroladores de gama alta: al no requerir KV cache y caber en ~48 MB en float32, permite experimentos de despliegue en dispositivos edge sin GPU.
- Evaluacion de tecnicas de entrenamiento progresivo: los Progressive Freeze permiten reproducir intervenciones incrementales sobre el backbone y medir su efecto con presupuestos de tokens muy reducidos.
- Prototipado de pipelines de generacion en ingles a nivel de completado de frases cortas o plantillas: util como componente minimo en prototipos de sistemas de generacion cuyo contexto nunca exceda los 128 tokens.
- Banco de pruebas para QA de dominio controlado: los slices KB permiten evaluar el comportamiento del modelo cuando se activan o desactivan topicos concretos en tareas de preguntas cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card referencia una seccion de evaluacion, pero no se han incluido cifras concretas de MMLU, HumanEval, GSM8K ni de otros benchmarks en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 48 MB en float32 para cargar el checkpoint completo (12,018,116 parametros × 4 bytes), mas el sobrecoste de activaciones, que con contexto de 128 tokens y `d_model` 320 es despreciable.
- GPU recomendadas: no se requiere GPU; el modelo caben en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y con margen amplio. Tambien es ejecutable en CPU.
- Cabe en consumer GPU: si, en cualquier GPU con mas de 100 MB de memoria libre.
- Opciones de despliegue: transformers de Hugging Face con `trust_remote_code=True` (la arquitectura es custom). No se mencionan pesos GGUF ni compatibilidad con llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anthracite-10M (Nebulixlabs) | 12,02 M | 128 | ingles | Apache 2.0 | Hugging Face, `transformers` con `trust_remote_code` |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria y tamano para realizar una comparativa cuantitativa. Los modelos tiny-LLM de aproximadamente 10-15 millones de parametros existentes en el ecosistema no se mencionan en la model card ni en los metadatos, por lo que no se incluyen datos de comparacion que no puedan verificarse.

## Limitaciones y advertencias

- Modelo experimental de investigacion: la propia model card lo describe como "research preview" y no como asistente de proposito general; no debe usarse en produccion con usuarios finales.
- Contexto muy corto: 128 tokens, lo que impide tareas que requieran contexto largo, conversaciones multi-turno extensas o documentos de entrada de cualquier longitud.
- Unico idioma soportado: ingles.
- Riesgo de alucinacion elevado: con solo ~330,9 millones de tokens vistos y 12 millones de parametros, la cobertura factica es minima y la generacion puede producir contenido incoherente o incorrecto.
- Ambito de conocimiento limitado: el conocimiento se concentra en los seis slices KB activos (ciencia, India, geografia, historia, matematicas y seguridad); los slices general y reserva no estan entrenados ni activos en este checkpoint.
- Riesgo de sesgo: los datos de pretraining proceden de texto web educativo y datos sinteticos sin filtros de sesgo descritos; no se documentan evaluaciones de sesgo ni de seguridad.
- Requiere `trust_remote_code=True`: la arquitectura es custom y no esta integrada de forma nativa en transformers, por lo que la ejecucion depende de codigo remoto del autor.
- Licencia Apache 2.0: permisiva para uso comercial, pero el caracter experimental y la ausencia de evaluaciones de seguridad desaconsejan reutilizacion directa en sistemas expuestos.
- Sin datos de benchmarks ni de latencia/throughput publicados, lo que dificulta evaluar su rendimiento frente a alternativas.
- Numero de descargas y likes en el Hub: 0 en ambos casos, lo que indica que el modelo es reciente (creado en diciembre de 2026) y no cuenta aun con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nebulixlabs/Anthracite-10M
- Organizacion en Hugging Face: https://huggingface.co/Nebulixlabs
- Repositorio GitHub de NebulixLabs: https://github.com/NebulixLabs
