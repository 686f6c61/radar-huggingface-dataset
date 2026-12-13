# kasui-ai/uta-oss-18b

## Resumen

uta-oss-18b es un modelo multimodal de tipo Mixture-of-Experts desarrollado por kasui-ai a partir de openai/gpt-oss-20b. Se trata de un fine-tune que reduce el numero de expertos por capa de 32 a 28 (poda por energia total, manteniendo los expertos MXFP4 nativos byte a byte identicos), lo que deja el total en 18.524.863.968 parametros con aproximadamente 3.600 millones activos. Incorpora ademas un encoder de vision InternViT-300M de 2880 dimensiones con un proyector entrenado, lo que lo convierte en un modelo image-text-to-text.

El objetivo declarado es ejecutar un modelo multimodal de contexto 128K en GPUs de consumo de 12 GB (y con un modo hibrido para 8 GB), mediante un paquete GGUF modular de 10,64 GB totales (10,29 GB de LM mas 0,35 GB de mmproj de vision) con cuantizacion sin fallbacks silenciosos, cache KV cuantizada y decodificacion especulativa `ngram-mod` con cero VRAM adicional.

Es relevante porque demuestra una via practica para llevar arquitecturas MoE multimodales de la familia gpt-oss a hardware modesto sin reentrenar los expertos, combinando poda de expertos, LoRA de atencion con router congelado y un encoder de vision ligero. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (24 capas: 12 full attention + 12 SWA-128), hidden_size 2880, 64 cabezas Q / 8 KV (head_dim 64), attention sinks aprendidos |
| Parametros totales | 18.524.863.968 (18,5B) |
| Parametros activos | ~3,6B (top-k = 4 expertos de 28 por capa) |
| Longitud de contexto | 131.072 tokens (128K) con Flash Attention y cache KV cuantizada (q8_0/q4_0 o q4_0/q4_0) |
| Tipos de cuantizacion | GGUF: MXFP4 nativo en expertos, Q5_1 (o Q8_0 en variante HQ) en embeddings/salida/attn q,k,v, Q6_K en attn_output, F32 en normas/routers/sinks; mmproj en Q8_0 o F16; variante F16 completa disponible |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint HF completo en `hf/`), GGUF (LM y mmproj modulares) |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-20b, un transformer MoE con 24 capas que alternan atencion completa y atencion de ventana deslizante de 128 tokens (SWA-128), hidden_size de 2880 y 64 cabezas de consulta frente a 8 de clave/valor. La intervencion principal es la poda de expertos de 32 a 28 por capa mediante corte por energia total, conservando los expertos MXFP4 nativos sin recuantizar (identicos byte a byte). El checkpoint resultante se denomina `te28_r1_alpha05` y se describe como el campeon global de la serie de experimentos.

El post-entrenamiento consiste en un LoRA de atencion con router congelado (r=16, alpha=32), fusionado a media escala en FP32 sobre los expertos MXFP4 intactos, con cero deriva del router. La parte de vision anade InternViT-300M con un proyector `mlp1` (projection_dim 2880) y las capas finales del ViT (20-23) entrenadas a partir de OpenGVLab/InternVL3_5-GPT-OSS-20B-A4B-Preview-HF (step-108). El formato de chat es OpenAI Harmony con canales `analysis`, `final` y `commentary`, mas los tokens de control de imagen de InternVL, con vocab_size de 201.088. El corte de conocimiento es junio de 2024, heredado del modelo base.

## Capacidades

- Generacion de texto y razonamiento en ingles con modo de analisis separado (canales Harmony, etiquetas think).
- Generacion de codigo, con resultados declarados de 91,77% pass@1 en HumanEval+.
- Razonamiento matematico, con 45,00% pass@1 en AIME 2025 (media de 2 semillas, tope de 32K tokens).
- Seguimiento de instrucciones (IFEval 80,04% a nivel de prompt).
- Vision: entrada image-text-to-text mediante encoder InternViT-300M, tokens de control `<img>`, `</img>` y `<IMG_CONTEXT>`.
- Soporte de tool calling y function calling a traves del formato Harmony (canal commentary).
- Capacidades de agente y razonamiento multi-paso mediante los canales de analisis del formato Harmony.
- Contexto largo de 128K tokens, util para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa `ngram-mod` sin consumo de VRAM, integrada en el launcher `serve_uta.py`.
- Multilingue limitado: la model card solo declara ingles.

## Casos de uso

- Asistencia de codigo en local: con 91,77% pass@1 en HumanEval+ y soporte de tool calling, puede integrarse en editores o pipelines de CI/CD para autocompletado, generacion de tests y revision de parches en una GPU de 12 GB.
- Analisis de documentos largos con imagenes: los 128K tokens de contexto permiten procesar contratos, informes o manuales con figuras incrustadas, extrayendo texto y respondiendo preguntas sobre el contenido visual y textual en una sola pasada.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo y puede invocar funciones (consultas a bases de datos, estado de pedidos) mediante el canal commentary de Harmony.
- Agentes autonomos de escritorio o servidor: el razonamiento multi-paso con canales de analisis y la decodificacion especulativa sin VRAM adicional permiten ejecutar bucles de agente en hardware de consumo sin degradar el presupuesto de memoria.
- Procesamiento de capturas de pantalla y formularios: el encoder de vision y el proyector entrenado permiten tareas de extraccion de campos, transcripcion de interfaces y conversion de imagenes a texto estructurado.
- Despliegue en el borde o en estaciones de trabajo modestas: el paquete GGUF de 10,29 GB con preset de 8 GB y 12 GB y el launcher `serve_uta.py` permiten servir el modelo con llama-server en equipos sin GPU de datacenter.
- Investigacion y re-cuantizacion: la variante F16 sin cuantizacion post-hoc y los mapas de tipos de tensor reproducibles facilitan experimentos de cuantizacion y evaluacion controlada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | uta-oss-18b |
|---|---|---|
| HumanEval+ | pass@1 (n=328) | 91,77 |
| IFEval | accuracy prompt-level (n=541) | 80,04 |
| MMLU-Pro (subconjunto emparejado 2K) | accuracy | 71,20 |
| AIME 2025 | pass@1 (media de 2 semillas, tope 32K) | 45,00 |

La model card indica mejoras respecto al checkpoint `stock_te28` de +1,22 pp en HumanEval+, +1,48 pp en IFEval y +0,35 pp en MMLU-Pro, pero la tabla comparativa completa con el modelo base de 32 expertos no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM medida: 10,59 GiB a contexto completo de 128K con el GGUF de 10,29 GB en una NVIDIA L4.
- Presets incluidos en `serve_uta.py`: `8gb`, `12gb`, `16gb` y `cpu`.
- GPU de 8 GB: modo hibrido `--preset 8gb` con el GGUF estandar.
- GPU de 12 GB: preset de 12 GB con contexto 128K y cache KV cuantizada.
- GPU de 16 GB o mas: variante HQ (10,77 GB) con embeddings y atencion en Q8_0, o mmproj F16 para vision sin perdida.
- GPU de 24 GB o mas: variante F16 (12,50 GB) para archivo o re-cuantizacion.
- Despliegue: llama.cpp / llama-server (version b12777 o superior) mediante `serve_uta.py`; el checkpoint HF completo en `hf/` permite otros runners compatibles con la arquitectura gpt-oss.
- Vision opcional: anadir 0,35 GB (Q8_0) o 0,65 GB (F16) de mmproj; omitible en modo solo texto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| uta-oss-18b | 18,5B | ~3,6B | 128K | Apache-2.0 | Vision, GGUF modular, orientado a 8-12 GB |
| openai/gpt-oss-20b | ~20B (32 expertos) | no disponible | no disponible | Apache-2.0 | Modelo base, sin vision integrada en esta ficha |
| stock_te28 (28E base) | no disponible | no disponible | no disponible | Apache-2.0 | Checkpoint intermedio de la poda, sin el post-entrenamiento LoRA |

Los datos de rendimiento del modelo base de 32 expertos y del checkpoint `stock_te28` no estan disponibles en la informacion proporcionada mas alla de las diferencias relativas citadas.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Corte de conocimiento en junio de 2024, heredado del modelo base.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de conocimiento factual y matematicas complejas (45% en AIME 2025).
- La poda de expertos puede degradar capacidades especializadas presentes en los 32 expertos originales; la model card solo reporta mejoras agregadas, no un analisis por dominio.
- La cuantizacion MXFP4 nativa de los expertos limita la precision frente a una version F16 completa; para maxima fidelidad debe usarse la variante F16.
- La vision depende de un proyector entrenado a partir de un tercer modelo (InternVL3_5), por lo que su comportamiento fuera de los dominios de entrenamiento no esta documentado.
- Aunque la licencia es Apache-2.0, la model card menciona archivos `NOTICE` y `USAGE_POLICY` que conviene revisar antes de un uso comercial.
- El despliegue optimizado depende de `serve_uta.py` y de una version concreta de llama-server (b12777+); otras configuraciones pueden requerir ajustes manuales.
- El modo de 8 GB es un preset hibrido que probablemente reduce contexto o precision; no se detallan sus limites exactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kasui-ai/uta-oss-18b
- Demo en linea: https://kasui.ai/
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Encoder de vision y proyector de referencia: https://huggingface.co/OpenGVLab/InternVL3_5-GPT-OSS-20B-A4B-Preview-HF
- Dataset HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset AIME 2025: https://huggingface.co/datasets/yentinglin/aime_2025
- llama.cpp (servidor compatible): https://github.com/ggml-org/llama.cpp
