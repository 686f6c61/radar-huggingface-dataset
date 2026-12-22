# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_12f03856

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_12f03856 es un modelo de lenguaje quimico preentrenado de tipo causal (arquitectura Qwen3) desarrollado por bisectgroup, disenado para generacion de moleculas representadas como cadenas SMILES. Con 31.928.064 parametros, se trata de un checkpoint pequeno orientado a tareas de generacion molecular atomwise, entrenado bajo parametrizacion de actualizacion maxima (muP) con ancho base d_base = 384.

El modelo resuelve el problema de generar estructuras quimicas validas en notacion SMILES mediante un transformer causal de escala reducida, lo que permite ejecutarlo en hardware muy modesto. Su relevancia practica radica en que sirve como pieza base dentro del ecosistema NovoMolGen para experimentos de diseno molecular, filtrado de compuestos y exploracion de espacios quimicos.

El checkpoint se distribuye en formato safetensors y bajo licencia Apache 2.0, con compatibilidad con text-generation-inference y endpoints. La model card advierte de un detalle critico: el modelo usa escalado de readout muP (logit_mult = 384 / d_model), por lo que debe cargarse mediante el helper `load_novomolgen` para aplicar correctamente el multiplicador de logits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen3 con parametrizacion muP |
| Parametros totales | 31.928.064 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible (dominio quimico: SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de tipo Qwen3 con 31,9 millones de parametros y ancho de modelo d_model = 384. Se entrena bajo parametrizacion de actualizacion maxima (muP) con ancho base d_base = 384, lo que implica que los logits deben escalarse como `logits = raw_logits * (384.0 / d_model)`. En este checkpoint concreto, al coincidir d_model con d_base, el multiplicador es 1, pero la model card insiste en cargar siempre a traves de `load_novomolgen` para instalar el hook de escalado de readout y evitar errores de temperatura efectiva si se reutiliza el mismo pipeline con otros anchos.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "smiles_atomwise" sugiere un entrenamiento orientado a la generacion token a token de cadenas SMILES a nivel de atomo, pero la model card no aporta detalles adicionales sobre el corpus ni el procedimiento de entrenamiento.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente cadenas SMILES de moleculas.
- Generacion molecular atomwise (construccion secuencial de estructuras).
- Modelado de lenguaje causal autoregresivo sobre notacion quimica.
- Integracion con el ecosistema transformers y text-generation-inference.
- Compatibilidad con endpoints de Hugging Face.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (dominio especializado en SMILES).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas que luego se filtran por propiedades fisicoquimicas (Lipinski, QED) y se validan con RDKit antes de pasar a docking o simulacion.
- Aumento de datos quimicos: dado un conjunto pequeno de moleculas etiquetadas, el modelo puede generar variantes estructurales para ampliar el dataset de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacios quimicos en investigacion: con 31,9 M de parametros, permite ejecutar barridos masivos de generacion en GPU consumer o incluso CPU, facilitando experimentos reproducibles de bajo coste.
- Filtrado y priorizacion de librerias: el modelo puede puntuar la probabilidad de secuencias SMILES existentes, sirviendo como modelo de lenguaje para reordenar librerias quimicas por plausibilidad estructural.
- Prototipado de pipelines de diseno molecular: al cargarse con `load_novomolgen` y soportar text-generation-inference, se integra facilmente en pruebas de concepto de generacion condicionada o no condicionada.
- Educacion e investigacion en quimica computacional: su tamano reducido y licencia Apache 2.0 permiten usarlo como banco de pruebas para estudiar el efecto de muP, tokenizacion atomwise y tecnicas de muestreo en generacion molecular.
- Generacion de moleculas con prompts quimicos: el modelo puede continuar prefijos SMILES, util para tareas de decoracion o extension de scaffolds.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 128 MB solo de pesos (31,9 M x 4 bytes), mas overhead de activaciones y KV cache; en la practica cabe holgadamente en cualquier GPU.
- VRAM estimada en fp16/bf16: aproximadamente 64 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso GPUs de gama baja o integradas; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GTX 1060 o superiores.
- Opciones de despliegue: transformers (carga via `load_novomolgen`), text-generation-inference (tag `text-generation-inference`), endpoints de Hugging Face. No se documenta soporte explicito de llama.cpp, Ollama o vLLM, aunque al ser un transformer Qwen3 estandar podria ser convertible.
- Latencia y throughput estimados: no disponibles. Dado el tamano reducido, se espera baja latencia y alto throughput en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise_12f03856 | 31,9 M | No disponible | SMILES / generacion molecular | Apache 2.0 | Hugging Face (1 descarga) |
| Alternativas de generacion molecular (p. ej. ChemGPT, MolGPT) | No disponible en la informacion proporcionada | No disponible | SMILES | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos equivalentes. El checkpoint es de nicho y muy reciente (creado en diciembre de 2026), con un unico descarga registrada en el Hub, por lo que no hay benchmarks publicos que permitan compararlo con ChemGPT, MolGPT u otros modelos de generacion molecular.

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos: como todo modelo de lenguaje quimico, puede producir cadenas sintacticamente incorrectas o quimicamente imposibles; es imprescindible validar con RDKit u otra herramienta antes de usar las moleculas.
- Escalado muP obligatorio: no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de readout; hacerlo en anchos distintos de 384 produce temperaturas efectivas incorrectas. En este checkpoint el multiplicador es 1, pero la carga via `load_novomolgen` sigue siendo recomendada.
- Sesgos del dataset de entrenamiento: no se documenta la composicion del corpus, por lo que el modelo puede estar sesgado hacia los espacios quimicos representados en el entrenamiento (p. ej. farmacos pequenos) y fallar en quimica organometalica, polimeros o moleculas grandes.
- Longitud de contexto no disponible: se desconoce la ventana maxima, lo que limita el diseno de moleculas muy grandes o la generacion condicionada con prompts largos.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene revisar la procedencia de los datos de entrenamiento (no documentada) por posibles implicaciones en quimica patentada.
- Modelo de nicho con muy poca adopcion (1 descarga, 0 likes): no hay validacion comunitaria ni reportes de fallos; para produccion se recomienda evaluacion propia exhaustiva.
- No soporta tool calling, agentes ni capacidades multimodales; su uso se limita a generacion de texto en el dominio SMILES.
- No se documentan tecnicas de alineacion (RLHF/DPO), por lo que no hay garantias de comportamiento seguro ante prompts maliciosos o fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_12f03856
- Repositorio del proyecto NovoMolGen (referenciado en la model card via `src.utils.runtime`): no disponible como URL publica en la informacion proporcionada
- Paper: no disponible
- Blog o demo: no disponible
