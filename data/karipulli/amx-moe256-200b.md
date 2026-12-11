# karipulli/amx-moe256-200b

## Resumen

amx-moe256-200b es un modelo de lenguaje de arquitectura mixta entre mezcla de expertos (MoE) y difusión por bloques, desarrollado por karipulli. Se trata de un modelo base sin ajuste conversacional, con 480 millones de parámetros totales y aproximadamente 15 millones activos por token, entrenado sobre 200.000 millones de tokens. Es la continuación directa de gdiamos/amx-moe256-20b, del que hereda arquitectura y tokenizador, pero multiplica por diez el volumen de entrenamiento y amplía el contexto de 2.048 a 16.384 tokens.

La relevancia de este modelo no reside en su tamaño, sino en su planteamiento experimental: combina un enrutador de expertos con producto de claves (product-key router) sobre bloques de 64 tokens y un esquema de difusión por bloques con 8 pasos de desenmascaramiento. El resultado es un modelo de escala reducida pensado para investigación en eficiencia de parámetros y en generación no autorregresiva, no para despliegue comercial generalista.

El modelo se distribuye con licencia "other" y un repositorio de 1,9 GB, lo que sugiere pesos en safetensors más el fichero auxiliar block0.safetensors, crítico para el correcto funcionamiento del enrutador. No se han publicado datos de idiomas soportados ni pipeline de inferencia estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y difusión por bloques |
| Parametros totales | 480 M (aproximadamente) |
| Parametros activos | Aproximadamente 15 M por token |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (incluye block0.safetensors) |

## Arquitectura y entrenamiento

El modelo consta de 6 capas con dimensión d=320 y una secuencia de mixers lin/swa/swa/lin/swa/lin (atención lineal y ventana deslizante alternadas). Las capas 1, 2 y 4 incorporan un MLP denso con activación ReLU² de 800 unidades. Las capas 0, 3 y 5 son capas MoE con 256 expertos de proyección 320→640→320, enrutador de producto de claves y 4 expertos activos por token (2 de ellos compartidos). El enrutamiento se calcula por bloque de 64 tokens a partir del bloque anterior (route_lag 1), con puntuaciones sigmoideas y sesgo de selección para equilibrar la carga. La generación emplea difusión por bloques de 64 tokens con 8 pasos de desenmascaramiento, lectura con pesos atados y vocabulario de 16.384 tokens.

El entrenamiento cubrió 1.017.253 pasos de 196.608 tokens cada uno (3 GPUs × 4 × 16.384), totalizando 200.000 millones de tokens, unas 417 tokens por peso. Se usó un esquema warmup-stable-decay con LR pico de 2,771e-3 y decaimiento lineal hasta el 10 % en el último 20 % de pasos. Los datos se dividieron en dos fases: una de foundation de 160.000 millones de tokens con ventanas de 8.192 tokens (web 13 %, matemáticas 9 %, QA de lectura 7,5 %, código_cc 7 %, web_syn 7 %, code_syn 6 %, papers 6 %, más wiki, Stack y libros de texto) y una fase de anneal de 40.000 millones de tokens con ventanas de 16.384 tokens y mayor peso de código y datos estilo SFT (code_ocr 12 %, sft_code 9 %, stem_sft 7 %, code_syn 7 %, sft_math 5 %, web reducido al 2 %).

Una particularidad técnica destacable es que el vector de estadística del bloque de ruta 0 se calculó una sola vez a partir de los pesos iniciales y debe cargarse desde block0.safetensors. Recalcularlo desde los pesos finales produce un vector casi ortogonal (coseno 0,005–0,09) y empeora la pérdida entre 0,2 y 0,3 nats en código.

## Capacidades

- Generación de texto mediante difusión por bloques con desenmascaramiento iterativo, no autorregresiva clásica.
- Razonamiento y matemáticas a nivel de modelo base, con datos específicos de matemáticas y STEM en el entrenamiento.
- Generación y reparación de código (Python y C++), con datasets dedicados de código y OCR de código.
- Enrutamiento condicionado por bloque con ventana de contexto de 16.384 tokens.
- No dispone de ajuste conversacional ni de plantilla de chat; es un modelo base.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad entrenada.
- Capacidades multilingües: no documentadas.
- Capacidades especiales: modo de difusión por bloques con 8 pasos de desenmascaramiento; no hay visión ni audio.

## Casos de uso

- Investigación en difusión por bloques: el modelo sirve como banco de pruebas para estudiar generación no autorregresiva con desenmascaramiento iterativo en un tamaño manejable (480 M parámetros), permitiendo experimentos de ablación sobre número de pasos y tamaño de bloque.
- Estudio de eficiencia MoE a pequeña escala: con 256 expertos y solo 4 activos por token, es útil para analizar equilibrio de carga, sesgo de selección y el efecto del enrutador de producto de claves en modelos de menos de 1.000 millones de parámetros.
- Reparación de código en pipelines de investigación: los resultados de entropía cruzada en HumanEvalFix-py y HumanEvalFix-cpp sugieren uso como componente de scoring o reranking en tareas de reparación automática, no como generador directo.
- Evaluación de modelos base frente a variantes SFT: al existir karipulli/amx-moe256-200b-sft-v1, permite comparar el efecto del ajuste supervisado sobre la misma arquitectura y datos de preentrenamiento.
- Reproducción de experimentos de escalado de tokens: con 200.000 millones de tokens y 417 tokens por peso, es adecuado para estudiar curvas de escalado y comparar con la variante de 20.000 millones de tokens.
- Docencia y divulgación sobre arquitecturas híbridas: su tamaño reducido y su documentación detallada de hiperparámetros facilitan explicar MoE, atención lineal y difusión por bloques en entornos académicos.

## Benchmarks y rendimiento

Resultados de entropía cruzada sobre soluciones de referencia (nats por token enmascarado; 8 sorteos de máscara fijos por tarea; menor es mejor):

| Modelo | HumanEvalFix-py | HumanEvalFix-cpp | MBPP+ |
|---|---|---|---|
| amx-moe256-200b (este modelo) | 1,796 | 1,991 | 2,541 |
| amx-moe256-200b con block0 recalculado | 2,061 | 2,193 | 2,735 |
| gdiamos/amx-moe256-20b | 3,013 | 2,889 | 3,532 |
| gdiamos/amx-moe256-20b-sft | 2,520 | 2,709 | 2,991 |

En el conjunto de validación de Sudnya sft-v1, el modelo obtiene 2,689 en las 112 filas limpias, frente a 3,733 de amx-moe256-20b antes de cualquier SFT. El autor advierte que 22 de las 134 filas de validación aparecen literalmente en los datos de preentrenamiento, por lo que deben reportarse solo las filas limpias. El pass@1 en estos benchmarks de código es prácticamente cero a este tamaño.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 480 M parámetros totales, en fp16 ocuparía aproximadamente 1 GB de pesos, pero el motor ScalarXLM y el fichero block0 añaden sobrecarga no cuantificada.
- GPU recomendadas: el entrenamiento se realizó con 3 GPUs y lotes de 4 × 16.384 tokens; para inferencia no se especifican modelos concretos.
- Cabe en GPU de consumo: probable por tamaño, pero no confirmado por el autor; requiere motor compatible con ScalarXLM (commit 3db3bd5 o posterior).
- Opciones de despliegue: ScalarXLM (commit 3db3bd5 o posterior) lee block0.safetensors; para empaquetado en motor AMX existe export_b0file.py en el repositorio karipulli/amx-moe256-200b-sft-v1. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MBPP+, menor mejor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amx-moe256-200b | 480 M (15 M activos) | 16.384 | 2,541 | other | Hugging Face |
| gdiamos/amx-moe256-20b | 480 M (15 M activos) | 2.048 | 3,532 | no disponible | Hugging Face |
| gdiamos/amx-moe256-20b-sft | 480 M (15 M activos) | 2.048 | 2,991 | no disponible | Hugging Face |
| karipulli/amx-moe256-200b-sft-v1 | 480 M (15 M activos) | 16.384 | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un modelo base sin ajuste conversacional: no responde bien a instrucciones ni mantiene diálogos sin una capa SFT adicional.
- Pass@1 prácticamente nulo en benchmarks de código a este tamaño; los resultados de entropía cruzada no implican capacidad generativa útil en producción.
- Riesgo elevado de alucinación y de texto incoherente por el esquema de difusión por bloques y el reducido número de parámetros activos.
- El vector block0 debe cargarse obligatoriamente; recalcularlo degrada la pérdida entre 0,2 y 0,3 nats en código, lo que puede pasar desapercibido en una integración descuidada.
- Contaminación de datos detectada: 22 de las 134 filas del conjunto de validación de Sudnya sft-v1 aparecen literalmente en el preentrenamiento, lo que invalida esas métricas si no se filtran.
- Idiomas soportados no documentados; el tokenizador proviene de amx-moe256-20b y el vocabulario es de solo 16.384 tokens, lo que limita la cobertura multilingüe.
- Licencia "other" sin texto de términos en la información disponible: es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Dependencia de un motor específico (ScalarXLM en un commit concreto) y ausencia de soporte documentado en frameworks de inferencia estándar.
- Con 17 descargas y 0 likes, no hay validación comunitaria ni informes independientes de comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karipulli/amx-moe256-200b
- Variante SFT: https://huggingface.co/karipulli/amx-moe256-200b-sft-v1
- Modelo predecesor: https://huggingface.co/gdiamos/amx-moe256-20b
- Predecesor con SFT: https://huggingface.co/gdiamos/amx-moe256-20b-sft
- Repositorio ScalarXLM (referencia en la model card, commit 33c230a, tag data/mas-1639-executed-tree-33c230a): no disponible como URL en la información proporcionada
- Script de exportación m2r_export.py (ruta amx/ref/m2r_export.py): no disponible como URL en la información proporcionada
- Script export_b0file.py (en el repositorio de la variante SFT): https://huggingface.co/karipulli/amx-moe256-200b-sft-v1
