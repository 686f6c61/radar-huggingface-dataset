# bisectgroup/NovoMolGen_qwen3_157m_selfies_atomwise_35a860f7

## Resumen

NovoMolGen_qwen3_157m_selfies_atomwise_35a860f7 es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Emplea la arquitectura Qwen3 (transformer decoder-only) con 161,8 millones de parametros y esta especializado en generacion de moleculas representadas en formato SELFIES mediante un esquema de tokenizacion atomwise. El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors compatible con la libreria transformers.

El checkpoint se entrena bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que implica que para esta configuracion (d_model = 768) el multiplicador de logits es 0,5 (logit_mult = 384 / 768). Este detalle es critico: muestrear directamente con AutoModelForCausalLM sin aplicar el factor de escala produce una temperatura efectiva incorrecta. El autor recomienda cargar el modelo mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado del readout.

El modelo resulta relevante para la comunidad de quimica computacional y descubrimiento de farmacos que necesita generar moleculas validas y diversas sin depender de infraestructura propietaria, ya que su licencia permisiva y su tamano reducido permiten ejecucion en GPU de consumo. La informacion publicada es escasa: no se documentan datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 161.814.528 (161,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 768 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de logits muP | 0,5 (384 / 768) |
| Tamano del repositorio | 6,5 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal estandar, adaptada al dominio quimico mediante una tokenizacion atomwise sobre representaciones SELFIES (Self-Referencing Embedded Strings). SELFIES garantiza que cualquier secuencia generada sea una molecula quimicamente valida, lo que elimina el problema de cadenas SMILES invalidas tipico de los modelos de lenguaje molecular basados en texto.

El entrenamiento se realiza bajo maximal-update parameterization (muP), una tecnica de escalado de hiperparametros que permite transferir ajustes de tasa de aprendizaje y otras constantes entre anchuras de modelo. Como consecuencia, los logits en la salida deben multiplicarse por 384 / d_model (en este caso 0,5) para obtener la temperatura efectiva correcta. El autor advierte explicitamente de no muestrear con AutoModelForCausalLM sin aplicar este factor. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas validas en formato SELFIES mediante tokenizacion atomwise.
- Generacion de texto autoregresiva en el dominio quimico (pipeline text-generation).
- Compatible con transformers y con text-generation-inference (endpoints_compatible).
- Carga mediante load_novomolgen con escalado muP automatico del readout.
- No se documentan capacidades de tool calling, agentes, vision, audio, razonamiento multi-paso ni multilingue.

## Casos de uso

- Generacion de librerias moleculares para cribado virtual: el modelo muestrea secuencias SELFIES que garantizan validez quimica, utiles para construir colecciones de compuestos candidatos antes de un filtrado por docking o propiedades ADMET.
- Exploracion de espacio quimico en descubrimiento de farmacos: al ser un modelo preentrenado pequeno, puede afinarse con datos de una serie concreta para generar analogos de un hit inicial.
- Aumento de datos para modelos predictivos: las moleculas generadas pueden usarse como datos sinteticos para entrenar clasificadores de propiedades o modelos QSAR.
- Prototipado en GPU de consumo: con 161,8 M de parametros, el checkpoint cabe en tarjetas de gama media, lo que permite experimentar con generacion molecular sin acceso a clústeres.
- Integracion en pipelines de quimica computacional: al exportarse en safetensors y cargarse con transformers, puede incorporarse a flujos existentes de generacion y evaluacion automatica de moleculas.
- Investigacion reproducible: la licencia Apache 2.0 y la publicacion abierta de pesos permiten replicar experimentos y comparar variantes de tokenizacion (selfies_atomwise) frente a otras representaciones.
- Generacion condicionada tras fine-tuning: el checkpoint preentrenado sirve como base para ajuste supervisado con prompts de propiedades o scaffolds, aunque el autor no documenta esta capacidad de forma explicita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,3-0,4 GB solo para pesos (161,8 M de parametros), mas overhead de activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100, H100 o L4 para despliegue en servidor.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta con al menos 4 GB de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (carga obligatoria via load_novomolgen para aplicar el escalado muP), text-generation-inference (el tag endpoints_compatible lo indica), y en principio llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta soporte oficial.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: el repositorio ocupa 6,5 GB, muy por encima del tamano de los pesos en fp16, lo que sugiere la presencia de otros ficheros (posiblemente checkpoints o artefactos adicionales) no detallados en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_157m_selfies_atomwise_35a860f7 | 161,8 M | no disponible | Quimica (SELFIES) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- Riesgo de muestreo incorrecto: si se carga con AutoModelForCausalLM sin aplicar el multiplicador muP (0,5 para d_model = 768), la temperatura efectiva de los logits sera erronea y la calidad de las moleculas generadas se degradara.
- Sesgos conocidos: no documentados, pero al ser un modelo entrenado sobre un dataset quimico no especificado, puede reflejar los sesgos de composicion de dicho dataset (infrarrepresentacion de ciertas clases quimicas).
- Riesgo de alucinacion: aunque SELFIES garantiza validez sintactica, no garantiza estabilidad, sintetizabilidad ni propiedades deseadas; las moleculas generadas deben filtrarse.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto ni el soporte multilingue; el modelo esta orientado a secuencias SELFIES, no a texto natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: la model card no documenta datos de entrenamiento, evaluacion ni benchmarks, por lo que no hay evidencia publicada de rendimiento; el tamano del repositorio (6,5 GB) frente al de los pesos sugiere artefactos adicionales no descritos; la carga depende de codigo del autor (src.utils.runtime) no empaquetado en el propio repositorio de forma estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_selfies_atomwise_35a860f7
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
