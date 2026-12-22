# bisectgroup/NovoMolGen_t5gemma_300m_smiles_atomwise_7d67165a

## Resumen

NovoMolGen_t5gemma_300m_smiles_atomwise_7d67165a es un checkpoint de un modelo de lenguaje quimico basado en la arquitectura t5gemma (encoder-decoder derivada de Gemma) desarrollado por bisectgroup. Esta especializado en generacion de moleculas representadas como cadenas SMILES mediante un tokenizador atomwise, lo que lo convierte en una herramienta de generacion molecular condicionada por texto dentro del ecosistema NovoMolGen.

El modelo cuenta con 302.452.736 parametros y una dimension de modelo (d_model) de 1024. Se ha entrenado bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con ancho base d_base = 384, lo que implica un factor de escala en la readout de logits de 384/1024 = 0.375. Este detalle es critico: la inferencia debe realizarse a traves de la utilidad `load_novomolgen`, que instala automaticamente el hook de escalado muP; usar directamente AutoModelForCausalLM o AutoModelForSeq2SeqLM produce temperaturas efectivas incorrectas.

Su relevancia actual radica en que aplica tecnicas de escalado muP a modelos quimicos pequenos, permitiendo reutilizar hiperparametros de entrenamiento entre anchos de modelo y facilitando el escalado sistematico de generadores moleculares. La licencia Apache 2.0 y el formato safetensors lo hacen directamente desplegable en entornos de investigacion y produccion quimica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, derivada de Gemma) |
| Parametros totales | 302.452.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder de la familia Gemma adaptada para tareas de text2text-generation. Con 302 millones de parametros y d_model = 1024, se trata de un modelo compacto orientado a generacion condicionada de moleculas en notacion SMILES con tokenizacion atomwise (cada atomo y enlace se representa como token individual, en lugar de fragmentos subword genericos).

El entrenamiento se realizo bajo maximal-update parameterization (muP) con ancho base d_base = 384. Bajo muP, la readout de logits debe escalarse por el factor 384 / d_model (aqui 0.375) para preservar la temperatura efectiva al cambiar el ancho del modelo. El checkpoint no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; estos datos figuran como no disponibles en la informacion proporcionada. La innovacion tecnica destacable es precisamente la aplicacion de muP a un modelo de lenguaje quimico, que permite transferir hiperparametros entre escalas y reducir el coste de ajuste al cambiar el tamano del modelo.

## Capacidades

- Generacion condicionada de moleculas en notacion SMILES a partir de texto (pipeline text2text-generation).
- Tokenizacion atomwise: representacion atomo a atomo de la molecula, adecuada para tareas de edicion y generacion estructural fina.
- Modelo de lenguaje quimico especializado (chemical language model), no un LLM generalista.
- Compatibilidad con la libreria transformers y con endpoints compatibles (tag endpoints_compatible).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: dado un prompt textual que describa propiedades deseadas, el modelo genera cadenas SMILES que pueden filtrarse posteriormente con docking o ADMET para priorizar compuestos.
- Aumento de datos para quimioinformatica: generar variantes estructurales de moleculas conocidas para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacio quimico en pipelines de generacion condicionada: integrar el modelo en un flujo text2text donde la descripcion de la molecula objetivo se traduce a SMILES candidatos.
- Filtrado y edicion de estructuras: gracias a la tokenizacion atomwise, el modelo puede emplearse en tareas de modificacion local de moleculas (sustitucion de atomos o grupos) manteniendo el resto de la estructura.
- Prototipado rapido en investigacion academica: con 302M de parametros y licencia Apache 2.0, es viable ejecutarlo en una GPU consumer para experimentos de generacion molecular sin infraestructura de gran escala.
- Baseline para estudios de escalado muP: el checkpoint sirve como referencia para validar la transferencia de hiperparametros muP entre anchos de modelo en el dominio quimico.
- Generacion de librerias virtuales: producir conjuntos de moleculas sinteticas para cribado virtual masivo en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 302M de parametros, en fp16 el peso ocupa aproximadamente 0.6 GB; en fp32, aproximadamente 1.2 GB. La VRAM total dependera de la longitud de secuencia y del batch, no documentados.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en GPU consumer (RTX 3060, RTX 4090) y en GPU de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: si, por el tamano de 302M de parametros.
- Opciones de despliegue: transformers (via `load_novomolgen`), endpoints compatibles. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo comparte familia (t5gemma) con otros checkpoints NovoMolGen del mismo autor, pero no se han facilitado sus cifras para una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_300m_smiles_atomwise_7d67165a | 302.452.736 | no disponible | apache-2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint requiere aplicar el escalado muP de readout (logit_mult = 384 / d_model = 0.375). Usar AutoModelForCausalLM o AutoModelForSeq2SeqLM directamente produce logits con temperatura efectiva incorrecta.
- La carga debe hacerse mediante `load_novomolgen`, que instala el hook de escalado; el codigo de ejemplo de la model card importa `src.utils.runtime`, que no forma parte del repositorio de Hugging Face y debe obtenerse del proyecto NovoMolGen.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del proyecto NovoMolGen.
- El modelo es un generador de SMILES; la validez quimica de las moleculas generadas debe verificarse externamente (por ejemplo, con RDKit) antes de cualquier uso en produccion.
- El tamano del repositorio (16.9 GB) es muy superior al de los pesos (302M parametros), lo que sugiere la presencia de artefactos adicionales no documentados en la model card.
- No se han publicado benchmarks, por lo que no es posible evaluar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_300m_smiles_atomwise_7d67165a
- Repositorio del proyecto NovoMolGen: no disponible en la informacion proporcionada.
- Paper, blog o demo: no disponibles en la informacion proporcionada.
