# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc

## Resumen

El modelo `semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc` es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro de la familia SemSimula, un programa de estudio sistemático de mecanismos tipo atención en modelos de lenguaje conservativos. No es un transformer: se trata de un modelo de energía basado en mecánica lagrangiana, donde cada fuerza que actúa sobre el estado de un token es el gradiente exacto de un potencial escalar, integrado mediante una capa CfC/BAOAB. El modelo tiene 77,2 millones de parámetros, una profundidad de L=2, una dimensión oculta de 384 y se entrena exclusivamente sobre OpenWebText en inglés.

Este checkpoint concreto es un instrumento de medición exploratorio, no una arquitectura propuesta para producción. Su propósito es aislar el efecto de una "ruta de campo de intercambio" (exchange field) inspirada en la atención: proyecciones por cabeza de query, key y value, con pesos de enrutado derivados del coseno entre query y key, pero con esos pesos mantenidos fijos respecto al estado que se desplaza, de modo que la fuerza resultante sigue siendo conservativa. Se compara contra variantes hermanas de la misma familia con idéntico presupuesto de entrenamiento (532,48 millones de tokens) para determinar cuánto de la capacidad de un transformer se puede recuperar con mecanismos conservativos.

La relevancia es fundamentalmente metodológica: el autor pre-registró seis predicciones antes del primer paso de entrenamiento y las seis se cumplieron, lo que convierte al modelo en evidencia reproducible sobre el papel relativo de dos rutas attention-like (campo de intercambio frente a lectura de registros) en modelos conservativos. Alcanza una perplejidad de validación de 54,27 en OpenWebText, un 9,0 % peor que un GPT-2 pequeño emparejado en parámetros y tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (energy-based, lagrangiano) con capa CfC/BAOAB; no transformer |
| Parametros totales | 77,2 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; entrenado y evaluado con bloques de 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); repo de 0,6 GB |
| Dimension oculta | 384 |
| Profundidad | L=2 |
| Cabezas de atencion (campo de intercambio) | 8 cabezas de anchura 48 |
| Registros virtuales | 32 (construidos y escritos, pero no leídos en este checkpoint) |
| Dataset de entrenamiento | Skylion007/openwebtext |
| Tokens de entrenamiento | 532.480.000 (32.500 pasos × 32 × 512) |

## Arquitectura y entrenamiento

La base del modelo es la variante F3.1 de la familia: un potencial aprendido Vθ, un potencial de pares Vφ y canales de contexto ξ, integrados por la capa CfC/BAOAB, donde toda fuerza es un gradiente. Sobre esa base, este checkpoint añade un campo de intercambio que actúa en cada capa: para cada token se calculan proyecciones por cabeza de query, key y value (8 cabezas de anchura 48), se derivan pesos de enrutado a partir del coseno entre query y key multiplicado por una escala aprendida por cabeza, y se aplica una matriz de lectura de vuelta al estado. La clave para mantener la conservatividad es que los pesos de enrutado se congelan respecto al estado que se desplaza, de modo que la fuerza aplicada es el gradiente exacto de un potencial. El enrutado está endurecido como en el checkpoint G3′: queries y keys normalizadas, escala limitada a 100 y recorte de gradiente de 0,3; las escalas por cabeza entrenadas quedaron entre 11,7 y 21,4, ninguna cerca del límite.

Los 32 registros virtuales siguen construyéndose y escribiéndose, y durante el entrenamiento actúa un término de repulsión entre ellos (coeficiente 0,05), pero nada los lee hacia los tokens, por lo que no pueden afectar a una predicción. Esto aísla la diferencia respecto a F3.1 exclusivamente en el campo de intercambio. El entrenamiento usó exactamente 532.480.000 tokens (32.500 pasos de 32 secuencias de 512 tokens), el mismo presupuesto, corpus, tokenizador y lotes de validación que el resto de modelos de la tabla comparativa. La ejecución se completó en una única sesión de Colab a 1,60 s/paso (14,5 horas), con 0 activaciones del watchdog y 0 picos; el 11,1 % de los pasos registrados tocaron el recorte de gradiente (72 de 650, norma máxima 1,24, todos entre los pasos 11.600 y 27.950). El monitor de fugas causales SCAF se mantuvo limpio en las siete auditorías (de 5k a 30k y en 32,5k), con perturbación futura exactamente 0 y coste de fuga ≤ 8,4e-5 nats.

## Capacidades

- Generación de texto autoregresiva en inglés sobre el corpus OpenWebText.
- Modelado de lenguaje a nivel de token con contexto de bloque de 512 tokens.
- Razonamiento de tipo mecánico conservativo: cada actualización de estado deriva de un potencial, lo que permite analizar trayectorias de energía.
- Enrutado tipo atención mediante campo de intercambio con pesos por cabeza, útil para estudiar mecanismos de inducción y copia.
- Soporte de copia en posiciones de inducción (coste de 2,61 nats, umbral 1,74), según las pruebas de eliminación del autor.
- No dispone de tool calling ni function calling.
- No dispone de modo de agente ni razonamiento multi-paso orquestado.
- No dispone de capacidades de visión ni audio.
- No dispone de modo thinking ni etiquetas think.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Investigación sobre mecanismos de atención en modelos conservativos: el modelo sirve para medir cuánta capacidad de un transformer se recupera sustituyendo la atención por un campo de fuerzas conservativo, comparando su perplejidad de 54,27 con las de las variantes hermanas bajo idéntico presupuesto de tokens.
- Estudios de ablación controlada: al diferenciarse de F3.1 solo en el campo de intercambio y de G3′ solo en la lectura de registros, permite aislar el efecto de cada ruta en un diseño factorial 2 × 2 reproducible.
- Validación de pre-registro científico: las seis predicciones fijadas antes del entrenamiento se cumplieron, por lo que el checkpoint es material de referencia para replicar experimentos de física de modelos.
- Análisis de conservatividad y estabilidad numérica: con 0 picos y 0 activaciones del watchdog en 32.500 pasos, es útil para estudiar la estabilidad de integradores BAOAB en entrenamiento de lenguaje.
- Docencia e ilustración de modelos basados en energía: permite mostrar en un caso real cómo se construye una fuerza como gradiente exacto de un potencial y cómo se mantiene la causalidad (auditorías SCAF limpias).
- Pruebas de infraestructura de evaluación de perplejidad: su protocolo de evaluación asentada (media de las tres últimas evaluaciones de 500 pasos en bloque 512) sirve como plantilla para pipelines de evaluación reproducibles en entornos con recursos limitados (una sola sesión de Colab).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Modelo | Perplejidad asentada (OpenWebText, bloque 512) | Parámetros | Relación vs GPT-2 emparejado |
|---|---:|---:|---:|
| Este modelo (XRB-F: campo de intercambio, sin lectura de registros) | 54,27 | 77,2 M | 1,090× |
| G3′ (campo de intercambio + ruta de registros) | 52,90 | 77,4 M | 1,062× |
| G2 (ruta de registros en lugar del campo) | 53,12 | 76,8 M | 1,066× |
| F3.1 (sin campo de intercambio) | 57,76 | 76,6 M | 1,160× |
| gpt2-matched (L=8) | 49,81 | 33,7 M | 1,000× |

Detalles del resultado: la perplejidad asentada es la media de las tres últimas evaluaciones (54,20; 54,39; 54,22); la mejor fue 52,50 en el paso 31.000 y la final 54,22, con diferencias de ±1 PPL entre evaluaciones consecutivas al final. En el paso 3.000 el modelo marcaba 114,76, frente a 113,52 de G3′ y 127,73 de F3.1. El campo de intercambio por sí solo mejora un 6,0 % a F3.1, mientras que la ruta de registros por sí sola mejora un 8,0 %; junto a los registros, el campo añade solo un 0,4 % (G3′ es un 0,4 % mejor que G2), lo que indica que ambas rutas se sustituyen en gran medida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 77,2 M de parámetros en precisión completa (fp32) el peso ronda los 0,31 GB, y en fp16 unos 0,15 GB, más el estado de activaciones para bloques de 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM debería bastar para inferencia en fp32 o fp16; el entrenamiento se realizó en una única sesión de Colab (GPU no especificada en la información disponible).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier tarjeta consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.), dado el reducido tamaño del modelo.
- Opciones de despliegue: al ser un modelo PyTorch no transformer, no es compatible directamente con vLLM, TGI, llama.cpp ni Ollama sin adaptación; requiere cargar los pesos con PyTorch y ejecutar el código de la familia SemSimula.
- Latencia y throughput: no disponibles; el único dato de rendimiento es de entrenamiento (1,60 s/paso en Colab con lotes de 32 × 512 tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (XRB-F) | 77,2 M | bloque 512 | 54,27 | CC-BY-4.0 | Hugging Face |
| G3′ (SemSimula Gen 3) | 77,4 M | bloque 512 | 52,90 | No disponible en la información | Hugging Face |
| G2 (SemSimula Gen 2) | 76,8 M | bloque 512 | 53,12 | No disponible en la información | Hugging Face |
| F3.1 (SemSimula Gen 3 base) | 76,6 M | bloque 512 | 57,76 | No disponible en la información | Hugging Face |
| gpt2-matched (L=8) | 33,7 M | bloque 512 | 49,81 | No disponible en la información | Hugging Face |

La comparación relevante es interna a la familia SemSimula, ya que no hay información sobre modelos conservativos comparables de otros autores. Frente al GPT-2 emparejado en presupuesto de tokens, este modelo queda un 9,0 % por detrás en perplejidad pese a tener más del doble de parámetros, lo que cuantifica el coste de la restricción conservativa en este régimen de escala.

## Limitaciones y advertencias

- Es un instrumento de medición exploratorio, no una arquitectura propuesta ni un modelo listo para producción; el propio autor lo describe así.
- Perplejidad de 54,27 en OpenWebText, un 9,0 % peor que un GPT-2 pequeño emparejado en tokens, pese a triplicar su número de parámetros.
- Solo inglés; no hay soporte multilingüe.
- Contexto efectivo limitado a bloques de 512 tokens durante entrenamiento y evaluación; no se documenta una ventana mayor.
- Riesgo de alucinación no evaluado en la información disponible; no se han publicado evaluaciones de factualidad, sesgo o toxicidad.
- Los 32 registros virtuales se construyen pero no se leen, por lo que no aportan información a la predicción en este checkpoint; no deben interpretarse como memoria funcional.
- El resultado depende de una única ejecución en una sesión de Colab, con diferencias de ±1 PPL entre evaluaciones consecutivas al final del entrenamiento.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (campo `verified: false` en el model-index).
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al ser un artefacto de investigación su idoneidad para producción es cuestionable por rendimiento y soporte de herramientas.
- No es compatible con los motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI) sin trabajo de adaptación.
- Las capacidades de tool calling, agentes y razonamiento multi-paso no están implementadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc
- Modelo base F3.1: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Modelo G3′ (campo de intercambio + registros): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Modelo G2 (ruta de registros): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Modelo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección SemSimula Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio del paper y notas complementarias: https://github.com/dimitarpg13/semsimula-paper
- Notas sobre costes de eliminación de acoplamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
