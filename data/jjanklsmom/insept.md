# Jjanklsmom/insept

## Resumen

`insept` es un modelo de lenguaje experimental publicado por el usuario Jjanklsmom en Hugging Face. Se trata de un checkpoint entrenado desde cero (*scratch*) sobre una arquitectura GPT-2, con 186 millones de parametros totales y una ventana de contexto de solo 256 tokens. El modelo se distribuye unicamente en formato GGUF para su uso con llama.cpp, en dos variantes: Q4_K_M y FP16.

El propio autor lo describe explicitamente como un "juguete experimental publico, no un asistente de produccion util". El entrenamiento se realizo sobre aproximadamente 735.000 tokens de datos sinteticos, listas de palabras, poemas generados mecanicamente y dialogos basados en plantillas, sin pesos preentrenados ni ajuste fino sobre conversaciones reales. El checkpoint fue "rescatado" (salvado parcialmente) e incluye una cabeza de salida inyectada y atada, por lo que no es una copia fiel del checkpoint original.

Su relevancia es, por tanto, puramente divulgativa o de investigacion sobre el proceso de entrenamiento desde cero y la conversion a GGUF, no como herramienta funcional. No hay benchmarks publicados, no hay evaluacion de calidad y el propio autor advierte de que la salida puede ser incoherente, malformada o insegura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), 149 tensores |
| Parametros totales | 186.069.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | Q4_K_M y FP16 (mezcla FP16/FP32: 50 tensores FP16 + 99 FP32) |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | other (archivo LICENSE del proyecto = MIT, pero los derechos del modelo, salidas y datos de terceros requieren revision) |
| Formato de pesos | GGUF (llama.cpp); arquitectura declarada `gpt2` |
| Tokenizer | personalizado, 65.636 entradas, embebido en el GGUF |
| Tamano del repo | 0,5 GB |
| Fecha de creacion | 2026-12-12 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura GPT-2 clasica de tipo decoder-only, con 149 tensores y una cabeza de salida (`head.weight`) inyectada y atada a las embeddings. El tokenizer es personalizado, con un vocabulario de 65.636 entradas, e incluye tokens para tailandes e ingles. La ventana de contexto es de 256 tokens, sin extension de contexto: el autor aclara que el manejo externo de `LongMemory`, retrieval y `QRaMola` son componentes separados y no estan integrados en el GGUF.

El entrenamiento se realizo desde cero, sin pesos preentrenados ni LoRA ni ajuste fino sobre datos reales, sobre aproximadamente 735.000 tokens compuestos por datos sinteticos, listas de palabras en tailandes e ingles (incluyendo jerga), poemas generados mecanicamente y dialogos basados en plantillas. No se documento el uso de RLHF, DPO ni ninguna fase de alineacion. El checkpoint es un "salvado": no se recupero el checkpoint remoto original completo, por lo que la fidelidad respecto al entrenamiento original no esta garantizada. Los dos GGUF publicados provienen de la misma conversion y no son modelos fusionados distintos.

## Capacidades

- Generacion de texto basica a partir de un prompt, con salida potencialmente incoherente o malformada.
- Soporte nominal de tailandes e ingles, aunque sin evaluacion de fluidez en ninguno de los dos idiomas.
- Etiquetas de formato de roleplay documentadas en `FORMAT.md` (por ejemplo `[joy]`, `*acciones*`, emojis, escenas/estado, imagen, markdown, codigo, `QRaMola`), aunque el autor advierte que su emision fiable no esta demostrada.
- No hay soporte verificado de tool calling ni de function calling.
- No hay soporte verificado de agentes ni de razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- No hay filtro de seguridad ni moderador de contenido.

## Casos de uso

- Estudio del proceso de entrenamiento desde cero: util para observar como se comporta un modelo GPT-2 pequeno entrenado con ~735k tokens sinteticos, comparandolo con modelos preentrenados de tamano similar.
- Practica de conversion a GGUF: sirve como ejemplo reproducible de conversion de un checkpoint a Q4_K_M y FP16 y de su carga en llama.cpp.
- Pruebas de integracion con llama.cpp y llama-server: permite validar pipelines de inferencia local con un modelo minimo y contexto de 256 tokens.
- Experimentacion con tokenizers personalizados: el vocabulario de 65.636 entradas y la mezcla th/en puede usarse para estudiar el comportamiento de tokenizadores bilingues en modelos pequenos.
- Docencia sobre limitaciones de los datos sinteticos: ilustra por que un modelo entrenado con plantillas y poemas mecanicos no generaliza a conversacion real.
- Pruebas de robustez frente a salidas malformadas: util para validar capas de saneamiento, filtros de tokens y validadores de salida en pipelines que deban tolerar texto incoherente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay evaluacion de calidad de roleplay, fluidez th/en, fiabilidad emocional, precision de jerga, salidas daninas, estafas, acoso, contenido adulto ni inyeccion de prompts.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en Q4_K_M (fichero de 129.286.016 bytes) y en torno a 0,4 GB en FP16 (376.921.248 bytes); el consumo real depende del backend y del KV cache.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Despliegue recomendado: llama.cpp (`llama-server -m insept_Q4_K_M.gguf -c 256 --port 18080`), con endpoint `/completion` compatible con la API de llama.cpp.
- vLLM y TGI no estan soportados de forma nativa para este formato y arquitectura segun la informacion disponible.
- Latencia y throughput: no disponibles; con 186M de parametros y contexto de 256 tokens se espera una latencia muy baja en hardware moderno, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de la misma categoria, y las diferencias de entrenamiento (desde cero, datos sinteticos, contexto de 256 tokens) hacen que la comparacion directa con modelos preentrenados de ~180M de parametros no sea significativa.

## Limitaciones y advertencias

- Modelo de juguete experimental: el autor lo declara explicitamente no apto para produccion.
- Salidas potencialmente incoherentes, malformadas, inseguras o con tokens no deseados.
- Sin filtro de seguridad ni moderador de contenido; el contenido y las salidas no estan certificados como libres de contenido explicito.
- Entrenado sobre ~735k tokens sinteticos, listas de palabras, poemas mecanicos y dialogos de plantilla; sin conversaciones reales ni pesos preentrenados.
- Contexto de solo 256 tokens, sin extension; el KV cache no amplia el contexto.
- Checkpoint salvado con cabeza de salida inyectada y atada; no es una copia fiel del checkpoint original.
- Sin evaluacion de sesgos, alucinacion, fluidez th/en, jerga, emociones ni robustez frente a inyeccion de prompts.
- Licencia `other`: el archivo LICENSE del proyecto es MIT, pero los derechos sobre el modelo, las salidas y los datos de terceros requieren revision antes de cualquier reutilizacion comercial o de pesos abiertos.
- La procedencia y atribucion de las fuentes de datos (tailandes, ingles, jerga) no estan completamente verificadas.
- El vocabulario "mature" del diccionario es leve y opcional, y no constituye una garantia de seguridad del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Jjanklsmom/insept
- Descarga Q4_K_M: https://huggingface.co/Jjanklsmom/insept/resolve/main/insept_Q4_K_M.gguf
- Descarga FP16: https://huggingface.co/Jjanklsmom/insept/resolve/main/insept_FP16.gguf
- Documentacion de formato (`FORMAT.md`): referenciada en la model card, no se proporciona URL directa en la informacion disponible.
- Licencia (`LICENSE`): referenciada en la model card, no se proporciona URL directa en la informacion disponible.
