# bisectgroup/NovoMolGen_qwen3_12m_smiles_atomwise_2b96b0a6

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico (chemical language models) preentrenados por bisectgroup para la generacion de moleculas, en concreto en representacion SMILES con tokenizacion atomwise. Este checkpoint concreto, `NovoMolGen_qwen3_12m_smiles_atomwise_2b96b0a6`, emplea la arquitectura Qwen3 con aproximadamente 11,8 millones de parametros y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo resuelve la tarea de modelado generativo de moleculas validas mediante un enfoque de lenguaje autoregresivo: se entrena sobre cadenas SMILES tokenizadas a nivel de atomo y se muestrea secuencia a secuencia. Es relevante porque aplica parameterizacion muP (maximal-update parameterization) con ancho base `d_base = 384`, lo que permite escalar el ancho del modelo manteniendo hiperparametros de entrenamiento estables; el checkpoint tiene `d_model = 256`, por lo que requiere un factor de escala en la lectura de logits (`logit_mult = 384 / 256 = 1.5`).

Es un modelo muy pequeno (12M), pensado para experimentacion, generacion de librerias quimicas y como base para fine-tuning, no para tareas generales de texto. La model card no documenta idiomas soportados ni datos de entrenamiento detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM), entrenado con muP |
| Parametros totales | 11.847.616 (~11,8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponible (dominio quimico: SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,7 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 (transformer causal de tipo decoder-only) configurada con ancho `d_model = 256` y un total de 11,85 millones de parametros. Se entrena bajo parameterizacion muP con ancho base `d_base = 384`, de modo que la lectura de logits debe escalarse por `logit_mult = 384 / d_model = 1,5`; la model card advierte explicitamente de no muestrear con `AutoModelForCausalLM` sin aplicar ese multiplicador, ya que la temperatura efectiva seria incorrecta. La carga debe hacerse mediante `load_novomolgen`, que instala el hook de escalado muP.

La tokenizacion es atomwise sobre cadenas SMILES, lo que significa que cada atomo (y sus atributos) se representa como un token, en lugar de tratar la molecula como caracteres o fragmentos arbitrarios. No se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion autoregresiva de cadenas SMILES, es decir, propuesta de moleculas en formato lineal valido.
- Modelado de distribucion de moleculas para muestreo, scoring y generacion condicionada (segun el uso de prompts SMILES parciales).
- Tokenizacion atomwise, adecuada para manipular estructuras a nivel de atomo.
- Escalado muP que facilita transferir hiperparametros entre anchos del modelo.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no disponibles; el dominio es quimico (SMILES).

## Casos de uso

- Generacion de librerias de moleculas virtuales: muestrear miles de SMILES validos para cribado virtual en descubrimiento de farmacos, aprovechando que el modelo esta entrenado en el dominio quimico.
- Fine-tuning para quimica medicinal: partir de este checkpoint de 12M para adaptarlo a una familia quimica concreta (por ejemplo, inhibidores de una diana) con coste computacional muy bajo.
- Completado de moleculas (scaffold completion): dado un fragmento SMILES como prompt, completar el resto de la estructura para explorar analogos.
- Optimizacion molecular guiada: usar el modelo como prior generativo dentro de bucles de optimizacion (por ejemplo, con filtros de propiedades o docking) para proponer candidatos.
- Experimentacion academica con muP: estudiar el efecto del escalado de ancho en modelos de lenguaje quimico con un checkpoint ligero y reproducible.
- Generacion de datos sinteticos para entrenar clasificadores o modelos de propiedades: producir moleculas etiquetables para aumentar datasets pequenos.
- Prototipado en CPU o GPU consumer: al tener 12M de parametros, permite iterar rapidamente en entornos sin GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 0,7 GB en safetensors; en fp32 ocuparia en torno a 47 MB de pesos (11,85M x 4 bytes), y en fp16/bf16 unos 24 MB. Con overhead de activaciones, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y tambien en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en iGPU.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen`, no directamente con `AutoModelForCausalLM` sin el escalado muP); text-generation-inference y endpoints compatibles segun los tags del Hub. No hay GGUF publicado, por lo que llama.cpp/Ollama requeririan conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera baja latencia y alto throughput en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_12m_smiles_atomwise | ~11,8M | no disponible | SMILES / quimica | Apache 2.0 | Hugging Face (12 descargas) |
| Modelos de lenguaje quimico de ~10-100M (p. ej. variantes ChemGPT) | no disponible | no disponible | SMILES | variable | no disponible en la informacion |
| Qwen3 base (familia generalista) | no disponible | no disponible | texto general | variable | no disponible en la informacion |

No se dispone de datos comparativos de rendimiento en la informacion proporcionada; la comparativa se limita a categoria y licencia.

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos o moleculas quimicamente inestables; no hay metricas publicadas de validez ni de novedad.
- El muestreo directo con `AutoModelForCausalLM` produce logits con temperatura efectiva incorrecta si no se aplica `logit_mult = 384 / d_model = 1,5`; es obligatorio usar `load_novomolgen`.
- No es un modelo de proposito general: no esta pensado para texto natural, codigo ni conversacion.
- No se documentan sesgos ni limitaciones de idioma porque el dominio es SMILES.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar el aviso de la model card sobre el escalado muP.
- Repositorio con muy poca traccion (12 descargas, 0 likes) y creado recientemente; no hay garantia de mantenimiento ni de soporte.
- El codigo de carga referenciado (`src.utils.runtime`) no forma parte del repo del modelo segun la informacion disponible; habra que obtenerlo del repositorio del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_12m_smiles_atomwise_2b96b0a6
- No se han encontrado en la informacion proporcionada otros enlaces (paper, blog, repositorio de codigo o demo).
