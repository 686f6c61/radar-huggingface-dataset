# kekj/psionic-qwen4-abliterated-gguf

## Resumen

kekj/psionic-qwen4-abliterated-gguf es una conversion a formato GGUF de un adaptador LoRA ya fusionado, OpenAgents/psionic-qwen4-abliterated, derivado a su vez del modelo base Qwen/Qwen4-35B-A3B. El autor, kekj, publica en diciembre de 2026 un repositorio de 0,1 GB con los pesos convertidos y un script que corrige una etiquetacion errónea de las matrices QKV, un defecto habitual en conversiones de modelos MoE con nombres de tensores no estándar.

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B (35 000 millones de parametros totales segun la nomenclatura del modelo base, con parametros activos no confirmados en la informacion disponible) y anade una capa de ajuste quirurgico de tipo LoRA orientada a eliminar los mecanismos de rechazo o censura (abliteration). El resultado es un modelo de generacion de texto sin filtros conversacionales, etiquetado como reasoning y uncensored, con licencia Apache 2.0.

Su relevancia inmediata es limitada pero concreta: se trata de un artefacto de distribucion para un adaptador muy reciente (menos de 150 descargas, cero likes) que resuelve un problema tecnico puntual de conversion y que sirve a quien necesite ejecutar el modelo abliterado en motores compatibles con GGUF (llama.cpp, Ollama, LM Studio) sin tocar las etiquetas de tensores a mano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen/Qwen4-35B-A3B); pesos convertidos a GGUF desde adaptador LoRA fusionado |
| Parametros totales | 35B segun el identificador del modelo base (no verificado en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo pesa 0,1 GB, compatible con cuantizaciones de un adaptador o de una variante muy reducida; no se especifican tipos concretos) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertidos desde PEFT/LoRA; safetensors no indicado en el repo) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4, segun los tags qwen4 y qwen4_moe. Sobre el modelo base se aplica un adaptador PEFT/LoRA (tags peft, lora, surgical-lora, abliterated) cuyo objetivo declarado es la supresion de las direcciones de activacion responsables del comportamiento de rechazo. Los detalles de datos de entrenamiento, numero de tokens, composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

La innovacion tecnica concreta de este repositorio es la correccion de etiquetas de las matrices QKV en la conversion a GGUF: el autor incluye un script en el repositorio para arreglar tensores mal etiquetados que, de otro modo, producirian una carga erronea de los pesos de atencion. Esta correccion es la razon de existir de esta fork frente al adaptador original de OpenAgents.

## Capacidades

- Generacion de texto en ingles con pipeline text-generation.
- Modo de razonamiento declarado en los tags (reasoning, openagents); el formato concreto de las etiquetas think no se detalla en la informacion disponible.
- Comportamiento sin rechazo cortical (abliterated, uncensored) para consultas que el modelo base rechazaria.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente, aunque el tag openagents sugiere integracion con frameworks de agentes.
- Capacidades multilingues: solo ingles declarado en el campo language.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Evaluacion de seguridad y red teaming: investigacion academica sobre resistencia a jailbreaks y sobre los efectos de la abliteration en la utilidad del modelo subyacente, ejecutando la variante localmente con llama.cpp sin depender de APIs.
- Generacion creativa sin restricciones tematicas: ficcion de genero, guiones o worldbuilding con contenido adulto o violento donde el modelo base aplicaria rechazos, aprovechando la capa de abliteration.
- Investigacion sobre comportamiento de modelos MoE 35B-A3B: este artefacto permite estudiar un adaptador PEFT conocido (surgical-lora) con pesos verificables y una conversion corregida de QKV, util como caso de referencia en papers de interpretabilidad.
- Despliegue en infraestructura confidencial o air-gapped: el tag confidential-cloud y el formato GGUF habilitan ejecucion local o en entornos aislados sin telemetria ni filtros externos, relevante en entornos de investigacion con datos sensibles.
- Prototipado de agentes con OpenAgents: el tag openagents indica compatibilidad funcional con ese ecosistema de agentes open source; util para pruebas de integraciones multi-paso en un modelo de 35B.
- Benchmark cualitativo de conversiones GGUF: el script de correccion de etiquetas QKV incluido en el repositorio sirve como ejemplo reproducible para otros desarrolladores que conviertan modelos MoE con especialistas de atencion agrupados.
- Generacion de codigo en entornos locales: heredada de Qwen4 en la medida en que el adaptador no degrade la capacidad de codigo, aunque no hay benchmarks que lo confirmen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma concreta. El repositorio pesa 0,1 GB y contiene principalmente el adaptador y el script de correccion, por lo que la VRAM real dependera del modelo base Qwen4-35B-A3B al que se aplique o del GGUF fusionado que el autor no documenta.
- GPU recomendadas: no especificadas. Para un MoE de 35B en cuantizacion 4 bits se requeririan del orden de 20-25 GB de VRAM, lo que en la practica implica A100 40 GB, H100 80 GB o dos RTX 4090; esta cifra es una estimacion generica y no figura en la informacion proporcionada.
- Compatible con consumer GPU: no confirmado; depende de la cuantizacion elegida y del soporte del motor GGUF.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio por el formato GGUF; vLLM y TGI no estan confirmados para esta conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kekj/psionic-qwen4-abliterated-gguf | 35B totales (base Qwen4-35B-A3B, MoE) | no disponible | Apache 2.0 | Hugging Face, GGUF | Abliterated, conversion corregida de QKV, 148 descargas |
| OpenAgents/psionic-qwen4-abliterated | no disponible | no disponible | Apache 2.0 (por herencia) | Hugging Face, PEFT/LoRA | Version original sin correccion de QKV documentada |
| Qwen/Qwen4-35B-A3B | 35B (MoE) | no disponible | Apache 2.0 | Hugging Face | Modelo base con filtros conversacionales intactos |

No se dispone de datos de benchmarks ni de contexto para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Alucinacion: la abliteration puede reducir la coherencia y la precision factual del modelo base, ya que elimina una direccion de activacion sin verificar su impacto en el resto de capacidades.
- Sesgos: no se documentan evaluaciones de sesgo; la supresion de mecanismos de rechazo incrementa el riesgo de completar contenido danino o sesgado si se usa en aplicaciones productivas.
- Idioma: solo ingles; el ajuste no ha sido validado en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 exige conservar avisos de derechos de autor y atribuciones; aunque la licencia es permisiva, el autor del adaptador debe respetar las condiciones del modelo base Qwen4.
- Fiabilidad del repositorio: el identificador keckj/psionic-qwen4-abliterated-gguf es de un autor con un modelo sin likes ni descargas previas significativas; la correccion QKV esta documentada pero no verificada por terceros.
- Contexto y cuantizacion: no se ofrece informacion sobre longitud de contexto soportada, tipos de cuantizacion publicados ni degradacion numerica por conversion.
- Uso comercial: legal bajo Apache 2.0, pero el contenido generado sin salvaguardas puede incurrir en responsabilidades que el usuario debe evaluar caso por caso.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/kekj/psionic-qwen4-abliterated-gguf
- Adaptador original citado: OpenAgents/psionic-qwen4-abliterated (repositorio de Hugging Face bajo esa ruta; URL no proporcionada en la informacion disponible)
- Modelo base: Qwen/Qwen4-35B-A3B (repositorio de Hugging Face bajo esa ruta; URL no proporcionada en la informacion disponible)
