# hexoxygen/qwen4-maple-88exp-hmx

## Resumen

`hexoxygen/qwen4-maple-88exp-hmx` es una cuantizacion secundaria en formato GGUF de un modelo Qwen4 de tipo MoE (mezcla de expertos) con 35B parametros totales y 3B activos, derivado a su vez de `AmSach/Qwen4-35B-A3B-MAPLE-GGUF`. El trabajo del autor consiste en adaptar la receta de expertos por capas del modelo original (88 expertos, 8 activos) a tipos de cuantizacion compatibles con el backend HTP de Hexagon, sustituyendo tres tipos no soportados (IQ2_S, IQ3_XXS, IQ3_S) por alternativas de la lista blanca (IQ2_XXS y Q3_K) y copiando byte a byte los 762 tensores restantes.

El resultado es un primer fragmento de 5,37 GiB con 881 tensores que permite ejecutar un MoE de 35B en hardware con memoria muy limitada, a costa de una perdida de calidad adicional frente a una cuantizacion directa desde F16. El segundo fragmento (el tensor `per_layer_token_embd.weight` en IQ4_NL, 10,73 GiB) no se incluye en el repositorio y debe descargarse del modelo base. Es relevante para desarrolladores que necesitan desplegar modelos MoE grandes en dispositivos con aceleradores Hexagon o en entornos con presupuesto de VRAM reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 88 expertos con 8 activos por token |
| Parametros totales | 35.293.408 (35B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (2,0625 bpw), Q3_K (3,4375 bpw), Q6_K, Q5_K, Q4_K, Q8_0, IQ4_NL, BF16, F16, F32 |
| Idiomas soportados | no disponible (la variante se etiqueta como -EN, lo que sugiere foco en ingles) |
| Licencia | other |
| Formato de pesos | GGUF (dividido en dos fragmentos) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo mezcla de expertos con 88 expertos y 8 activos por token, segun la receta de expertos por capas del modelo `Qwen4-35B-A3B-MAPLE`. La cuantizacion de este repositorio aplica un mapeo de tipos por capa: los tensores `ffn_gate_exps` y `ffn_up_exps` de las capas 0-31 pasan de IQ2_S a IQ2_XXS; los `ffn_down_exps` de las capas 0-23 y los `ffn_gate_exps`/`ffn_up_exps` de las capas 32-39 pasan de IQ3_XXS a Q3_K; y los `ffn_down_exps` de las capas 24-39 pasan de IQ3_S a Q3_K. Los tensores no expertos se mantienen sin cambios: 150 en Q6_K, 121 en Q5_K, 30 en Q4_K, 112 en Q8_0, 2 en IQ4_NL, 22 en BF16, 1 en F16 y 324 en F32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de esta ficha es la compatibilidad con el backend HTP de Hexagon: en HTP, los tiles IQ2_XXS no presentan inflacion (2,0625 bpw), mientras que los tiles Q3_K ocupan 4,0 bpw en memoria (un 16 % de inflacion respecto al tamano de archivo de 3,4375 bpw). El repositorio incluye ademas una importance matrix de 88 expertos (`imatrix_k88_code_tool.gguf`) y una lista de tipos por tensor (`tensor_types_qwen4_88exp_htp.txt`) para reproducir la cuantizacion con `llama-quantize`.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Capacidad de codigo y uso de herramientas, inferida del nombre de la importance matrix (`code_tool`), aunque no se documentan detalles.
- Soporte multilingue no confirmado; la variante se etiqueta como -EN.
- No se documentan capacidades de vision, audio, modo thinking ni agentes multi-paso.
- Compatibilidad con el backend HTP de Hexagon para ejecucion en hardware Qualcomm.

## Casos de uso

- Despliegue en dispositivos con acelerador Hexagon: el modelo esta cuantizado especificamente para HTP, por lo que es adecuado para ejecutar un MoE de 35B en hardware Qualcomm con memoria limitada.
- Inferencia en equipos con poca VRAM: el primer fragmento ocupa 5,37 GiB y el segundo 10,73 GiB, lo que permite cargar el modelo en GPUs de gama media o en memoria unificada.
- Entornos de desarrollo con llama.cpp: al ser GGUF, se integra directamente en `llama.cpp` y herramientas derivadas como Ollama o llama-server.
- Reproduccion de cuantizaciones: el repositorio incluye la importance matrix y la lista de tipos por tensor para que otros autores reproduzcan o adapten la receta a otros backends.
- Experimentacion con MoE de bajo rango de bits: util para investigar el impacto de IQ2_XXS y Q3_K en la calidad de modelos MoE grandes.
- Evaluacion de calidad de cuantizacion secundaria: sirve como referencia para medir la perdida de calidad de una cuantizacion IQ2_S a IQ2_XXS frente a una cuantizacion directa desde F16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16,1 GiB en total (5,37 GiB del primer fragmento mas 10,73 GiB del segundo fragmento en IQ4_NL); en HTP los tiles Q3_K ocupan 4,0 bpw, con un 16 % de inflacion.
- El tensor `per_layer_token_embd.weight` debe colocarse en CPU con `-ot per_layer_token_embd=CPU`.
- GPU recomendadas: no disponible; el modelo esta orientado a Hexagon/HTP, aunque al ser GGUF puede ejecutarse en GPU con llama.cpp.
- Cabe en GPU de consumo con 16 GB o mas de VRAM (por ejemplo, RTX 4080/4090) si se dispone de los dos fragmentos.
- Opciones de despliegue: llama.cpp (con `llama-quantize` para reproducir), y potencialmente Ollama o llama-server al ser GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hexoxygen/qwen4-maple-88exp-hmx | 35B totales, 3B activos | no disponible | other | GGUF, 2 fragmentos (segundo externo) |
| AmSach/Qwen4-35B-A3B-MAPLE-GGUF | 35B totales, 3B activos | no disponible | no disponible | GGUF, modelo base |
| Qwen4-35B-A3B-MAPLE-88exp-EN-UD-IQ2_S | 35B totales, 3B activos | no disponible | no disponible | GGUF, origen de la conversion |

## Limitaciones y advertencias

- La cuantizacion es secundaria (IQ2_S a IQ2_XXS e IQ3 a Q3_K), por lo que la calidad es inferior a una cuantizacion directa desde F16.
- El segundo fragmento no esta en el repositorio: hay que descargarlo del modelo base y renombrarlo manualmente.
- La licencia es "other" sin detalles publicados; es necesario revisar los terminos del modelo base antes de un uso comercial.
- El tensor `per_layer_token_embd.weight` debe permanecer en CPU, lo que anade requisitos de memoria del sistema.
- En HTP, los tiles Q3_K tienen un 16 % de inflacion de memoria respecto al tamano de archivo.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma.
- La variante esta etiquetada como -EN; el soporte multilingue no esta confirmado.
- El repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/hexoxygen/qwen4-maple-88exp-hmx
- Modelo base: https://huggingface.co/AmSach/Qwen4-35B-A3B-MAPLE-GGUF
