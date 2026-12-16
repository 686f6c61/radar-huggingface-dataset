# bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_35a860f7

## Resumen

NovoMolGen (`qwen3_157m_smiles_gpe_35a860f7`) es un checkpoint preentrenado de un modelo de lenguaje quimico de tipo transformer, desarrollado por bisectgroup, orientado a la generacion de moleculas representadas en notacion SMILES. Se enmarca en la familia NovoMolGen, que emplea la arquitectura Qwen3 como base y la parametrizacion muP (maximal-update parameterization) para escalar el ancho del modelo de forma controlada.

El checkpoint tiene 158.906.112 parametros (aproximadamente 158,9 M) y un ancho de modelo (`d_model`) de 768, lo que implica un multiplicador de lectura muP de `384 / 768 = 0,5`. La model card advierte explicitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar ese multiplicador, ya que la temperatura efectiva de los logits seria incorrecta; la carga debe hacerse mediante la funcion `load_novomolgen`, que instala el hook de escalado.

Su relevancia radica en que es un modelo pequeno y especializado (158 M de parametros) bajo licencia Apache 2.0, pensado para tareas de generacion molecular y quimica computacional, y compatible con el ecosistema transformers y text-generation-inference. No se dispone de informacion sobre idiomas soportados ni sobre resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según tags y model card) |
| Parametros totales | 158.906.112 (aprox. 158,9 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Ancho de modelo (d_model) | 768 |
| Multiplicador de lectura muP | 0,5 (384 / 768) |
| Libreria | transformers |
| Tamano del repositorio | 5,7 GB |

## Arquitectura y entrenamiento

La model card identifica el checkpoint como un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, con arquitectura Qwen3 (tag `qwen3`) y ancho `d_model = 768`. El entrenamiento se realiza bajo parametrizacion muP con ancho base `d_base = 384`, de modo que los logits se escalan como `logits = raw_logits * (384.0 / d_model)`; para este checkpoint el factor es 0,5. Esta tecnica de parametrizacion permite transferir hiperparametros optimos entre anchos de modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplico RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. El tag `smiles` en el identificador sugiere que los datos de entrenamiento estan en notacion SMILES, aunque no se detalla la composicion.

## Capacidades

- Generacion de texto especializada en quimica y generacion molecular (tags `chemistry` y `molecular-generation`).
- Generacion de moleculas en notacion SMILES, segun el identificador del checkpoint.
- Compatible con el pipeline `text-generation` de transformers y con text-generation-inference (`endpoints_compatible`).
- Carga mediante `load_novomolgen`, que aplica automaticamente el escalado de lectura muP.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, dado su entrenamiento especifico en quimica y su tamano reducido que permite ejecucion en hardware modesto.
- Filtrado y priorizacion de librerias quimicas: al ser un modelo de lenguaje quimico, puede puntuar o completar moleculas parciales en pipelines de generacion de librerias combinatorias.
- Aumento de datos para modelos de propiedades moleculares: generar SMILES sinteticos para ampliar datasets de entrenamiento de predictores de propiedades (solubilidad, toxicidad, etc.), siempre con validacion quimica posterior.
- Prototipado rapido en investigacion academica: con 158,9 M de parametros y licencia Apache 2.0, es adecuado para experimentos de bajo coste en entornos con una sola GPU consumer.
- Integracion en servicios de inferencia con TGI: la compatibilidad con text-generation-inference y `endpoints_compatible` permite desplegarlo como endpoint de generacion de texto en infraestructura existente.
- Generacion condicionada de moleculas en pipelines de diseno molecular: el checkpoint puede servir como base para fine-tuning en tareas especificas (generacion condicionada a propiedades, scaffolds, etc.) gracias a su licencia permisiva y tamano manejable.
- Educacion y demostraciones de modelos de lenguaje aplicados a quimica: su tamano permite ejecutarlo en cuadernos interactivos y entornos docentes sin infraestructura especializada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 158,9 M de parametros, en precision completa (fp32) serian aproximadamente 0,64 GB de pesos, y en fp16/bf16 aproximadamente 0,32 GB, sin contar overhead de activaciones ni cache KV (estimacion derivada del numero de parametros, no publicada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo es compatible con GPU consumer (por ejemplo, RTX 3090/4090) y con GPU de datacenter (A100, H100), aunque el autor no especifica recomendaciones.
- Cabe en GPU consumer: si, por el numero de parametros (158,9 M), aunque no se documenta requisito minimo oficial.
- Opciones de despliegue: transformers (carga via `load_novomolgen`), text-generation-inference (tag `endpoints_compatible`). No se mencionan llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se indica que el checkpoint pertenece a la familia NovoMolGen (variantes con arquitectura Qwen3 y parametrizacion muP), pero no se detallan otros checkpoints concretos ni sus metricas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 157m smiles gpe | 158,9 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Escalado muP obligatorio: no debe usarse `AutoModelForCausalLM` directamente sin aplicar `logit_mult = 384 / d_model` (0,5 en este checkpoint); de lo contrario, la temperatura efectiva de los logits es incorrecta. La model card exige cargar mediante `load_novomolgen`.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; al ser un modelo generativo de SMILES, es esperable que produzca cadenas quimicamente invalidas, por lo que se recomienda validacion con herramientas de quimica computacional (no indicado por el autor).
- Limitaciones de contexto o idioma: no disponible; no se especifica longitud de contexto ni idiomas soportados.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial con atribucion y sin garantia; no se documentan restricciones adicionales.
- Caveats para produccion: el repositorio tiene un tamano de 5,7 GB, superior a lo esperado para 158,9 M de parametros en safetensors, lo que sugiere la presencia de artefactos adicionales no detallados; el modelo registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de uso en produccion.
- No se documentan datos de entrenamiento, alineacion ni evaluacion, lo que limita la confianza para despliegues criticos.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_35a860f7
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
