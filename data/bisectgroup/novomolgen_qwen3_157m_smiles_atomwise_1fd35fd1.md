# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_1fd35fd1

## Resumen

NovoMolGen_qwen3_157m_smiles_atomwise_1fd35fd1 es un modelo de lenguaje quimico preentrenado de 158 millones de parametros desarrollado por bisectgroup, orientado a la generacion de moleculas representadas en notacion SMILES. Se construye sobre la arquitectura Qwen3 (transformer decoder-only) y se distribuye como checkpoint de la familia NovoMolGen, con licencia Apache 2.0.

El modelo se entrena bajo parametrizacion maximal-update (muP) con anchura base d_base = 384, lo que exige aplicar un multiplicador de lectura (logit_mult = 384 / d_model = 0.5 para este checkpoint con d_model = 768) para obtener una temperatura efectiva correcta durante el muestreo. La libreria de carga `load_novomolgen` instala automaticamente este hook de escalado.

Su relevancia radica en que ofrece un modelo quimico compacto, de codigo abierto y compatible con el ecosistema Transformers y text-generation-inference, pensado para tareas de generacion molecular atomwise en SMILES sin necesidad de infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; se asume posible cuantizacion estandar, no documentada) |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de la familia Qwen3 con dimension de modelo d_model = 768 y 158 millones de parametros totales. Se entrena bajo parametrizacion maximal-update (muP) con anchura base d_base = 384, lo que implica que la lectura de logits debe escalarse por el factor 384 / d_model = 0.5 en este checkpoint para preservar la temperatura efectiva de muestreo. El entrenamiento se realiza sobre representaciones SMILES con un esquema de generacion atomwise (token a token sobre atomos y enlaces).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF o DPO. La innovacion tecnica destacable es el uso de muP para permitir escalado de anchura consistente entre checkpoints de la familia NovoMolGen.

## Capacidades

- Generacion de texto en el dominio quimico: produccion de cadenas SMILES validas para moleculas.
- Generacion molecular atomwise: construccion secuencial de atomos y enlaces.
- Compatibilidad con el ecosistema Transformers (`AutoModelForCausalLM`) y text-generation-inference.
- Integracion con endpoints compatibles (tag `endpoints_compatible`).
- Carga mediante `load_novomolgen`, que aplica el escalado muP de lectura.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de bibliotecas moleculares virtuales: el modelo puede muestrear miles de SMILES validos para cribado virtual en descubrimiento de farmacos, aprovechando su entrenamiento especifico en el dominio quimico.
- Filtrado y priorizacion de candidatos: combinado con modelos de propiedades (ADMET, docking), sirve como generador de propuestas iniciales que luego se evaluan computacionalmente.
- Aumento de datos para modelos predictivos: generar moleculas sinteticas para equilibrar datasets de propiedades quimicas escasas.
- Exploracion de espacio quimico en investigacion: muestreo condicionado por prefijos SMILES para explorar analogos de compuestos conocidos.
- Integracion en pipelines de diseno generativo: servir como componente de generacion dentro de flujos mas amplios que incluyen evaluacion y optimizacion multiobjetivo.
- Prototipado rapido en entornos de investigacion: al ser un modelo de 158M parametros con licencia Apache 2.0, permite experimentacion local sin restricciones comerciales.
- Generacion de moleculas para validacion de pipelines de quimioinformatica: util como fuente controlada de SMILES para probar herramientas de parsing y analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,32 GB para pesos (158M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- El tamano del repositorio es de 9,5 GB, lo que sugiere la presencia de multiples artefactos (posibles checkpoints intermedios, optimizador o ficheros adicionales) que no afectan a la inferencia.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien A100/H100 para despliegues por lotes.
- Cabe holgadamente en GPU consumer.
- Opciones de despliegue: Transformers, text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documenta soporte explicito de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise_1fd35fd1 | 158M | no disponible | Quimica (SMILES) | Apache 2.0 | Hugging Face |
| Modelos quimicos comparables de la misma categoria | no disponible | no disponible | Quimica | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` sin aplicar el multiplicador muP (logit_mult = 0.5) produce logits con temperatura efectiva incorrecta; es obligatorio usar `load_novomolgen`.
- Riesgo de generacion de SMILES invalidos o quimicamente implausibles; se recomienda validacion con RDKit u otra herramienta de quimioinformatica.
- No se documentan sesgos especificos, pero al ser un modelo de dominio quimico entrenado sobre un dataset no descrito, puede reflejar sesgos de la distribucion de entrenamiento (p. ej., sesgo hacia ciertas clases de compuestos).
- No se documenta la longitud de contexto soportada, lo que limita el diseno de prompts largos.
- No se documentan idiomas soportados; el modelo opera sobre notacion SMILES, no sobre lenguaje natural multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad o seguridad de las moleculas generadas.
- El modelo tiene 18 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion comunitaria.
- No se documenta soporte para tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_1fd35fd1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
