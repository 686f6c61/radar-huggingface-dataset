# bisectgroup/NovoMolGen_qwen3_32m_selfies_atomwise_5db0ca28

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados por bisectgroup para generacion de moleculas. Este checkpoint concreto, `NovoMolGen_qwen3_32m_selfies_atomwise_5db0ca28`, utiliza una arquitectura Qwen3 de aproximadamente 33,7 millones de parametros y se ha entrenado sobre representaciones SELFIES con tokenizacion atomwise, lo que permite trabajar con moleculas como secuencias de texto manteniendo validez quimica.

El modelo esta disenado para tareas de generacion molecular y modelado de lenguaje quimico, un nicho donde los LLM generalistas rinden mal por la naturaleza no natural del lenguaje SELFIES. Al tratarse de un checkpoint pequeno (32M), es adecuado para experimentacion rapida, fine-tuning y despliegue en entornos con recursos limitados.

La relevancia de este checkpoint radica en su entrenamiento bajo maximal-update parameterization (muP) con ancho base `d_base = 384`. Esto permite transferir hiperparametros entre anchos de la familia NovoMolGen sin reajuste, aunque exige aplicar el multiplicador de readout `logit_mult = 384 / d_model` (que en este caso vale 1) para muestrear correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 33.715.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente FP32/BF16) |
| Idiomas soportados | no disponible (lenguaje quimico SELFIES, no lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal estandar. El checkpoint pertenece a la familia NovoMolGen y se ha entrenado con representaciones SELFIES (Self-Referencing Embedded Strings) tokenizadas a nivel de atomo (`atomwise`), lo que garantiza que las cadenas generadas sean moleculas validas por construccion. El nombre del checkpoint incluye `5db0ca28`, que corresponde a un identificador de configuracion o run de entrenamiento.

El detalle tecnico mas destacable es el uso de muP (maximal-update parameterization) con ancho base `d_base = 384`. Bajo muP, la escala de los logits de salida debe multiplicarse por `384 / d_model` para mantener una temperatura efectiva consistente entre modelos de distinto tamano. En este checkpoint `d_model = 384`, por lo que el multiplicador es 1, pero la model card advierte explicitamente de que no se debe muestrear con `AutoModelForCausalLM` sin aplicar el hook de escalado, y recomienda cargar mediante `load_novomolgen`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SELFIES con validez quimica garantizada.
- Modelado de lenguaje quimico: probabilidad de secuencias moleculares, scoring y generacion condicionada.
- Tokenizacion atomwise, adecuada para representar atomos individuales y sus enlaces.
- Compatible con la libreria `transformers` y con text-generation-inference (tags de Hub).
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.
- Capacidades multilingues en lenguaje natural: no disponibles (el modelo opera sobre SELFIES).

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: el modelo muestrea SELFIES validos que se convierten a SMILES y se filtran por propiedades fisicoquimicas, acelerando el cribado inicial.
- Fine-tuning sobre librerias quimicas especificas: al ser un modelo de 32M, se puede reentrenar en una unica GPU consumer sobre datasets de moleculas de un dominio concreto (por ejemplo, inhibidores de una diana).
- Scoring y prior en generacion condicionada: se usa como distribucion previa en tecnicas de muestreo guiado (beam search, constrained decoding) para sesgar la generacion hacia propiedades deseadas.
- Exploracion de espacio quimico: muestreo masivo de moleculas para analisis de diversidad estructural y cobertura de scaffolds.
- Prototipado en pipelines de quimica computacional: integracion en notebooks o scripts para generar moleculas de prueba antes de lanzar campanas de sintesis.
- Educacion e investigacion: modelo pequeno y ligero para ensenar tecnicas de modelado de lenguaje aplicado a quimica sin requerir infraestructura grande.
- Benchmark base para comparar tokenizaciones (atomwise frente a otras) y parametrizaciones (muP frente a SP) en tareas de generacion molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (33,7M parametros, ~135 MB de pesos) y menos aun en BF16/FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU sin problemas.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, incluso integradas) y en Raspberry Pi para inferencia basica.
- Opciones de despliegue: `transformers` (via `load_novomolgen`), text-generation-inference (tag `text-generation-inference`), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no documentado).
- Latencia y throughput estimados: no disponibles; por el tamano, el throughput en GPU es muy alto (miles de tokens por segundo), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen qwen3 32M (este) | 33,7M | no disponible | Generacion molecular SELFIES | Apache 2.0 | Hugging Face |
| Qwen3 32M base | ~32M | no disponible | Texto general | Apache 2.0 | Hugging Face |
| ChemLLM / MolT5 | no disponible | no disponible | Quimica / moleculas | variable | Hugging Face |
| Modelos SMILES/SELFIES tipo ChemGPT | variable | no disponible | Generacion molecular | variable | Hugging Face |

No hay datos de benchmarks publicados que permitan comparar rendimiento numerico con alternativas.

## Limitaciones y advertencias

- El modelo no genera lenguaje natural: su dominio es exclusivamente SELFIES; usarlo fuera de ese dominio produce resultados sin sentido.
- No se han publicado datos sobre sesgos, composicion del dataset ni cobertura quimica, por lo que puede estar sesgado hacia los scaffolds presentes en el corpus de entrenamiento.
- Riesgo de alucinacion quimica: aunque SELFIES garantiza validez sintactica, la molecula generada puede ser inestable, toxica o sinteticamente inviable.
- La model card advierte de que no se debe muestrear con `AutoModelForCausalLM` sin aplicar el multiplicador de muP; en este checkpoint el multiplicador es 1, pero el incumplimiento de la carga via `load_novomolgen` puede romper el comportamiento esperado.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero no hay garantias de idoneidad para aplicaciones farmaceuticas reales.
- No se documenta la longitud de contexto, lo que limita saber el tamano maximo de molecula representable.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta: no ha sido validado por la comunidad.
- Para produccion en drug discovery se requiere validacion experimental adicional; no debe usarse como unico criterio de seleccion de candidatos.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_selfies_atomwise_5db0ca28
- Repositorio del autor: no disponible
- Paper: no disponible
- Blog o demo: no disponible
