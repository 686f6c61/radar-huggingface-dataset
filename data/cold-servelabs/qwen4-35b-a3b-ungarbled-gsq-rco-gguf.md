# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Ungarbled-GSQ-RCO-GGUF es una distribución de pesos cuantizados en formato GGUF del modelo Qwen4-35B-A3B, publicada por Cold-Serve Labs, un laboratorio independiente de IA de pesos abiertos. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, con licencia Apache-2.0, y esta variante concreta aplica una corrección de pesos (weight-only) destinada a mitigar las fugas de tokens entre idiomas (cross-script y same-script) en aleman, frances y japones, con mejoras observadas en polaco y neerlandes.

La particularidad de esta publicacion es que fusiona los pesos corregidos sobre las cuantizaciones GSQ-RCO de ISTA-DASLab, preservando de forma bit-identica (SHA-256) los 690 tensores no adaptados, incluidos los 256 expertos enrutados por capa del MoE, la tabla de embeddings `token_embd` en BF16 residente en CPU, la tabla n-gram PLE compartida de 20,5B y la cabeza de decodificacion especulativa MTP embebida en `blk.40`. Se ofrecen tres cuantizaciones de baja VRAM (`Q2_K_XL`, `IQ3_XXS`, `IQ3_S`) pensadas para ejecucion en GPUs de consumo.

El modelo es relevante ahora porque aborda un problema practico concreto: las fugas de tokens entre idiomas en modelos multilingues de gran tamano, un fallo que degrada la calidad en produccion para idiomas no ingleses. La correccion se aplica a nivel de pesos, sin enmascaramiento de tokens en tiempo de ejecucion, lo que la hace desplegable directamente en llama.cpp y compatible con decodificacion especulativa integrada. El autor advierte ademas que esta version v1 ha sido superada por una v2, aunque los archivos v1 se conservan por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con MTP (multi-token prediction) y decodificacion especulativa integrada |
| Parametros totales | 20.480.458.752 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (etiquetado como A3B, pero sin cifra exacta en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO: `Q2_K_XL`, `IQ3_XXS` (recomendada), `IQ3_S`; tambien existen variantes estandar `UD-Q4_K_XL`, `UD-Q6_K`, `Q8_0` en otro repositorio |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards de 2 archivos por cuantizacion) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados por capa, etiquetado como `qwen4exp`. Incluye una tabla n-gram PLE (probablemente "positional language embedding" o similar) compartida de 20,5B parametros, una capa MTP (`blk.40`) para decodificacion especulativa multi-token, y un proyector de vision opcional. El modelo base se distribuye en BF16 con licencia Apache-2.0.

El entrenamiento especifico de esta variante consiste en una correccion de pesos (weight-only) aplicada mediante PEFT: 251 modulos LoRA (250 proyecciones no-expertas del cuerpo fusionadas en F16 y `output.weight`/`lm_head` fusionada en F32) que dan lugar a 221 tensores GGUF adaptados. El autor reporta un `rel_delta` de 7,2e-4 en la cabeza de salida con `rho = 1.000000`, es decir, sin perdida por redondeo. El resto de tensores (690) permanecen bit-identicos al modelo GSQ-RCO de ISTA-DASLab. No se especifican en la informacion el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO. La innovacion destacable es la fusion directa sobre cuantizaciones GSQ-RCO preservando la decodificacion especulativa MTP integrada.

## Capacidades

- Generacion de texto multilingue en aleman, frances, japones, polaco, neerlandes, ingles y chino.
- Mitigacion de fugas de tokens entre idiomas (cross-script chino/hangul y same-script ingles/idioma extranjero) en aleman, frances y japones, con mejoras zero-shot en polaco y neerlandes.
- Decodificacion especulativa MTP integrada para acelerar la inferencia.
- Soporte de vision mediante proyector opcional (mencionado en la model card).
- Compatibilidad con llama.cpp, LM Studio y Ollama (formato GGUF).
- Capacidad de razonamiento en modo "Thinking-HIGH" (referida en la comparacion con v2).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.

## Casos de uso

- Generacion de contenido en aleman, frances y japones: el modelo corrige las fugas de tokens que degradan la calidad en estos idiomas, por lo que es adecuado para redaccion, traduccion y atencion al cliente en estos mercados sin necesidad de enmascaramiento en tiempo de ejecucion.
- Despliegue en GPUs de consumo: con cuantizaciones de 16,7 a 17,6 GiB de VRAM estimada (con `token_embd` en CPU), cabe en tarjetas de 24 GB como la RTX 4090, lo que permite servir el modelo en estaciones de trabajo sin hardware de datacenter.
- Inferencia de baja latencia con decodificacion especulativa: la cabeza MTP integrada acelera la generacion de tokens, adecuada para asistentes interactivos y chatbots en tiempo real.
- Procesamiento multilingue en produccion con llama.cpp: al ser GGUF y compatible con llama.cpp, LM Studio y Ollama, se integra en pipelines locales o edge sin dependencias de la nube.
- Investigacion sobre sesgos y fugas linguisticas: el repositorio conserva checksums SHA-256 y pesos bit-identicos, lo que facilita la reproducibilidad en estudios de contaminacion entre idiomas.
- Aplicaciones con vision (si se usa el proyector opcional): tareas de descripcion de imagenes o comprension visual multilingue, aunque la informacion sobre el proyector es limitada.
- Generacion en polaco y neerlandes sin entrenamiento especifico: las mejoras zero-shot reportadas permiten cubrir estos idiomas con calidad razonable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card reporta metricas internas de recuperacion y correlacion de pesos, no de calidad de tarea:

| Metrica | Q2_K_XL | IQ3_XXS | IQ3_S |
|---|---|---|---|
| Recuperacion GSQ-RCO base | 97,7% | 99,6% | 99,1% |
| `rho` cuerpo (min / media) | 0,9860 / 0,9976 | 0,9860 / 0,9976 | 0,9860 / 0,9976 |
| `rho` `lm_head` | 1,0000 | 1,0000 | 1,0000 |
| Tamano shard 1 | 16,74 GiB | 17,70 GiB | 18,64 GiB |
| VRAM estimada GPU | ~15,7 GiB | ~16,7 GiB | ~17,6 GiB |

Ademas, la model card reporta una ablacion causal sobre `presence_penalty`: con `presence_penalty=1.5` (preset oficial de Qwen4) la tasa de fuga en aleman pasa del 25% al 70% (2,85x) y la densidad de fuga en japones se multiplica por 13,8 (de 0,56 a 7,77 palabras por 1000). Con la version v2 se reporta una reduccion de fugas multilingues del 64,0% al 9,1% verificado (15,2% sin filtrar).

## Requisitos de hardware

- VRAM estimada para inferencia: ~15,7 GiB (`Q2_K_XL`), ~16,7 GiB (`IQ3_XXS`, recomendada) y ~17,6 GiB (`IQ3_S`), asumiendo `token_embd` residente en CPU.
- La tabla n-gram PLE (`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf`, 20,27 GiB) se mapea en CPU con mmap y no consume VRAM; debe descargarse una sola vez y sirve para las tres cuantizaciones.
- GPU recomendadas: RTX 4090 (24 GB) o superior para las tres cuantizaciones; A100 y H100 tambien son validas. Cabe en GPUs de consumo de 24 GB; para 16 GB habria que recurrir a `Q2_K_XL` con margen ajustado.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama; el formato es GGUF y el modelo base tambien esta disponible en safetensors para vLLM/TGI (no confirmado para esta variante).
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP integrada deberia reducirlos frente a inferencia sin MTP, pero no se aportan cifras.
- Requisito critico de muestreo: ejecutar con `presence_penalty=0.0` (o `--presence-penalty 0.0`), nunca con el preset oficial de 1,5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled-GSQ-RCO (este) | 20,48B totales | no disponible | GGUF GSQ-RCO Q2-IQ3 | Apache-2.0 | Correccion de fugas DE/FR/JA, MTP integrado |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 20,48B totales | no disponible | GGUF GSQ-RCO | Apache-2.0 | Base sin correccion de fugas; 690 tensores identicos |
| Qwen/Qwen4-35B-A3B (base) | 20,48B totales | no disponible | safetensors BF16 | Apache-2.0 | Modelo original sin correccion |
| Qwen4-35B-A3B-Ungarbled-v2 (sucesor) | 20,48B totales | no disponible | GGUF GSQ-RCO | Apache-2.0 | Fugas reducidas al 9,1% verificado; recomendado por el autor |

## Limitaciones y advertencias

- Version superada: el autor indica que v1 ha sido reemplazada por v2 (con la correccion alemana de Max77788990), que reduce las fugas del 64,0% al 9,1% verificado; los usuarios nuevos deberian migrar a v2.
- Requiere `presence_penalty=0.0`: el preset oficial de Qwen4 (1,5) multiplica por 2,85 la fuga en aleman y por 13,8 la densidad de fuga en japones; usar el valor por defecto degrada gravemente la salida.
- Riesgo de alucinacion: no se documenta en la informacion; aplican los riesgos habituales de los modelos de lenguaje, sin datos especificos.
- Sesgos conocidos: no disponibles; el foco de la correccion es linguistico (fugas entre idiomas), no de sesgo social.
- Cobertura limitada a siete idiomas (de, fr, ja, pl, nl, en, zh); otros idiomas no estan corregidos ni evaluados.
- La correccion se aplica solo a los 221 tensores adaptados; el resto (690) es bit-identico al modelo base, por lo que los fallos del base no corregidos persisten.
- No hay benchmarks estandar publicados, por lo que la calidad de tarea frente a alternativas no puede verificarse con datos de la informacion.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4 y de la tabla n-gram PLE de ISTA-DASLab.
- El repositorio pesa 79,7 GB y requiere descargar shards y archivos complementarios (tabla n-gram de 20,27 GiB, proyector de vision opcional).

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Version v1 estandar (Q4-Q8): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-GGUF
- LoRA v1: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA
- Sucesor v2 (LoRA): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- Sucesor v2 (GSQ-RCO GGUF): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF
- Sucesor v2 (GGUF): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF
- LoRA de correccion alemana: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Web del laboratorio: https://coldservelabs.com
- Investigacion: https://coldservelabs.com/research
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
- Paper referenciado: arXiv:2604.18556
- Paper referenciado: arXiv:2605.00649
