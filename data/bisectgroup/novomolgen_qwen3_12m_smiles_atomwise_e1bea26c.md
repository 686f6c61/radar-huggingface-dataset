# bisectgroup/NovoMolGen_qwen3_12m_smiles_atomwise_e1bea26c

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados orientados a la generacion de moleculas, desarrollada por bisectgroup. Este checkpoint concreto, `NovoMolGen_qwen3_12m_smiles_atomwise_e1bea26c`, emplea la arquitectura Qwen3 como backbone con aproximadamente 11,85 millones de parametros y esta especializado en la generacion de cadenas SMILES (representacion lineal de moleculas) mediante un esquema de tokenizacion atomwise. Se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con la libreria transformers y con text-generation-inference.

El modelo destaca por haberse entrenado bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, una eleccion de diseno poco habitual en modelos de lenguaje quimico que permite escalar hiperparametros entre distintos anchos de red. Para este checkpoint, con `d_model = 256`, el multiplicador de logits en la readout es `logit_mult = 384 / 256 = 1.5`, un detalle critico que debe aplicarse al muestrear para no alterar la temperatura efectiva.

Su relevancia practica radica en que ofrece un modelo pequeno (apto para inferencia en CPU o GPU consumer) y especializado en generacion molecular, lo que lo hace util como componente en pipelines de descubrimiento de farmacos, generacion de librerias quimicas o filtrado de candidatos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un lanzamiento muy reciente o poco difundido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer causal, backbone de lenguaje) con tokenizacion atomwise para SMILES |
| Parametros totales | 11.847.616 (aproximadamente 11,85 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF) |
| Idiomas soportados | no disponible (dominio quimico: cadenas SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura Qwen3, un transformer causal decoder-only, adaptada al dominio quimico mediante una tokenizacion atomwise sobre cadenas SMILES. El checkpoint tiene `d_model = 256` y 11,85 millones de parametros totales, lo que lo situa en la categoria de modelos pequenos de lenguaje especializado. La tokenizacion atomwise implica que los atomos y sus atributos se representan como unidades discretas en lugar de caracteres individuales, lo cual suele mejorar la validez sintactica de los SMILES generados.

El entrenamiento se realizo bajo maximal-update parameterization (muP) con ancho base `d_base = 384`. En muP, la readout de logits debe escalarse por `384 / d_model`; para este checkpoint eso equivale a `logit_mult = 1.5`. La model card advierte explicitamente que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar ese multiplicador, porque la temperatura efectiva de los logits seria incorrecta en anchos distintos de 384. El metodo recomendado es cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado de la readout. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto especializado en cadenas SMILES de moleculas.
- Generacion de moleculas validas sintacticamente gracias a la tokenizacion atomwise.
- Modelado de lenguaje causal autoregresivo (text-generation).
- Compatible con text-generation-inference y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (dominio quimico, no lenguaje natural).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de librerias quimicas virtuales: el modelo puede muestrear grandes conjuntos de cadenas SMILES validas para alimentar cribados virtuales o entrenamiento de modelos de prediccion de propiedades, aprovechando su tokenizacion atomwise para reducir errores de sintaxis.
- Descubrimiento de farmacos asistido: como generador previo en pipelines de drug discovery, proponiendo candidatos moleculares que luego se filtran por propiedades ADMET o docking.
- Aumento de datos para quimioinformatica: generar moleculas sinteticas para balancear datasets de propiedades quimicas o entrenar clasificadores con clases poco representadas.
- Prototipado rapido en investigacion: al tener solo 11,85 M de parametros, permite experimentar con generacion molecular en una GPU consumer o incluso en CPU, ideal para pruebas de concepto academicas.
- Generacion condicionada en pipelines de optimizacion molecular: integrar el modelo como generador dentro de bucles de optimizacion (por ejemplo, geneticos o bayesianos) que evaluan cada SMILES propuesto con un oraculo de propiedades.
- Educacion y divulgacion: servir como ejemplo didactico de modelos de lenguaje quimico y de la aplicacion de muP en dominios cientificos, gracias a su tamano reducido y a la documentacion del escalado de readout.
- Inferencia en entornos con recursos limitados: despliegue en contenedores o dispositivos edge donde no cabe un LLM generalista, usando text-generation-inference o transformers con el loader especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 24 MB en fp32 (11,85 M x 4 bytes) para los pesos, mas overhead de activaciones y KV cache; en la practica cabe holgadamente en cualquier GPU con 1 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: transformers con `load_novomolgen` (metodo recomendado por el autor), text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`). No se documentan variantes GGUF ni soporte explicito de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_12m_smiles_atomwise | 11,85 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de generacion molecular con LLM (p. ej. ChemGPT, MolGPT) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |
| LLM generalista pequeno (p. ej. Qwen3 de menor tamano) | ~0,6 B en adelante | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos de la misma categoria. Las alternativas mencionadas son referencias genericas y no se han verificado sus especificaciones en esta consulta.

## Limitaciones y advertencias

- Requiere aplicar el multiplicador de readout muP (`logit_mult = 1.5` para `d_model = 256`) al muestrear; usar `AutoModelForCausalLM` directamente produce logits con temperatura efectiva incorrecta.
- El modelo esta especializado en SMILES y no es un LLM generalista; su uso fuera del dominio quimico no esta respaldado por la documentacion.
- No se documentan datos sobre sesgos, tasas de alucinacion o validez sintactica de los SMILES generados.
- No se especifica la longitud de contexto soportada, lo que limita el diseno de prompts largos o generaciones extensas.
- No se documentan metodos de cuantizacion ni formatos GGUF, por lo que el despliegue en llama.cpp u Ollama no esta garantizado.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de un checkpoint muy reciente y sin validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- No hay informacion sobre el dataset de entrenamiento, lo que impide evaluar posibles sesgos hacia ciertos espacios quimicos.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_12m_smiles_atomwise_e1bea26c
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
