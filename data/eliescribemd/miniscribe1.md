# ElieScribeMD/MiniScribe1

## Resumen

ScribeMD Mini 0.2.1 (identificador `ElieScribeMD/MiniScribe1`) es un modelo de 4B parámetros especializado en la generación de notas clínicas a partir de la transcripción de una visita médica. Lo desarrolla ElieScribeMD y es un fine-tune LoRA de Qwen3.5-4B de Alibaba Cloud, cuantizado a 4 bits en formato GGUF (Q4_K_M) para ejecutarse íntegramente en un teléfono móvil. El modelo ocupa 2,8 GB y necesita unos 3,3 GB de RAM, de modo que ningún dato del paciente sale del dispositivo.

El problema que resuelve es el de la documentación clínica ambiental (*ambient scribe*): convertir una conversación médico-paciente en una nota estructurada (por ejemplo, con plantilla SOAP) sin que el clínico tenga que redactarla manualmente. Es relevante porque demuestra que un modelo pequeño, afinado y cuantizado puede reducir de forma medible las alucinaciones y los errores críticos en un dominio de alto riesgo, manteniendo el despliegue en local por motivos de privacidad.

El modelo es el motor por defecto de la aplicación móvil ScribeMD en teléfonos de 6, 8 y 12 GB de RAM. La versión 0.2.1 mantiene los pesos de 0.2.0 y solo corrige la fusión de 48 tensores para que el GGUF cargue en versiones antiguas de llama.cpp (como llama.rn 0.12.9).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención y componentes SSM (heredada de Qwen3.5-4B); fine-tune LoRA |
| Parametros totales | 4.326.350.848 (aproximadamente 4,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en el ejemplo de uso (`-c 8192`); límite nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, 4 bits); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (entrenamiento principal); francés, español, alemán, árabe y turco funcionan pero con menor calidad; coreano y hebreo no soportados |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`scribemd-mini-0.2.1-Q4_K_M.gguf`) |
| Tamano del fichero | 2.815.886.656 bytes (2,8 GB) |
| RAM necesaria | aproximadamente 3,3 GB |
| SHA-256 | `e8bd7d55c859a52874f3a4a9ff66076d6cf206ec6f7e2ed207fe22649e529b73` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer de 4,3B parámetros que combina capas de atención con componentes de tipo SSM (state space model), tal como se deduce de los nombres de tensores `attn_qkv`, `attn_gate`, `ssm_beta` y `ssm_alpha` mencionados en la model card. Sobre esa base se aplica un fine-tune LoRA orientado a la redacción de notas clínicas y después una cuantización a 4 bits (Q4_K_M).

Los datos de entrenamiento son visitas desidentificadas de ScribeMD en Estados Unidos, con transcripciones y las notas correspondientes escritas por clínicos. La versión 0.2 añade 5.450 ejemplos respecto a 0.1 en el formato de prompt exacto de la aplicación: 7 plantillas distintas, aproximadamente un 15 % de notas en francés, español o alemán, y visitas largas. No se detalla el número total de tokens de entrenamiento ni si hubo RLHF o DPO. La innovación técnica principal es el ajuste fino sobre un formato de prompt muy específico (sistema con reglas de fidelidad estricta y usuario con plantilla y transcripción), que el modelo espera encontrar en producción.

## Capacidades

- Generación de notas clínicas estructuradas a partir de transcripciones de visitas, con plantillas como SOAP y encabezados Markdown de nivel 2.
- Fidelidad al contenido dicho: reglas explícitas para no añadir síntomas, hallazgos, constantes, dosis, diagnósticos ni planes no mencionados.
- Distinción entre clínico y paciente a partir del contenido del texto, aunque la transcripción no tenga etiquetas de hablante ni puntuación.
- Marcado explícito de secciones no cubiertas con el literal "Not discussed".
- Copia exacta de números, unidades, nombres de fármacos y dosis tal como se dijeron.
- Multilingüe limitado: inglés como idioma principal, con francés, español, alemán, árabe y turco funcionales pero más débiles.
- Ejecución en dispositivo mediante llama.cpp, sin conexión a red.
- No dispone de tool calling, function calling ni capacidades de agente multi-paso documentadas.
- No dispone de visión, audio ni modo de razonamiento extendido documentados (el audio de entrada lo procesa la aplicación, no el modelo).

## Casos de uso

- Redacción de notas de visita en aplicación móvil: el modelo recibe la transcripción y la plantilla y devuelve la nota estructurada; encaja en el flujo de ScribeMD en teléfonos de 6, 8 y 12 GB por su huella de 3,3 GB de RAM y su ejecución local.
- Documentación con privacidad estricta: al no salir los datos del dispositivo, es adecuado para entornos donde la transcripción no puede enviarse a la nube por normativa o política interna.
- Borrador previo a revisión clínica: el modelo genera un borrador que el profesional revisa y corrige, reduciendo el tiempo de tecleo sin sustituir el juicio clínico.
- Despliegue en portátiles y equipos de sobremesa con llama.cpp: útil para clínicas que quieren una prueba de concepto local sin infraestructura GPU.
- Investigación sobre fidelidad en dominios de alto riesgo: sirve como caso de estudio de cómo un fine-tune pequeño y cuantizado reduce hechos no soportados y errores críticos frente al modelo base.
- Generación de notas en inglés para visitas de atención primaria y especialidades con plantilla SOAP, siempre que la transcripción no supere aproximadamente 5.800 tokens.
- Soporte multilingüe secundario: visitas en francés, español o alemán pueden procesarse, aunque con calidad inferior y revisión más cuidadosa.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre 50 visitas estadounidenses reservadas, con cada nota evaluada por un juez LLM (GPT-6.2 Astra), comparando con Qwen3.5-4B sin ajustar a la misma cuantización de 4 bits:

| Por nota | Qwen3.5-4B sin ajustar | ScribeMD Mini |
|---|---|---|
| Hechos no soportados | 8,24 | 3,00 |
| Omisiones | 6,04 | 4,92 |
| Errores críticos (medicación, dosis, lateralidad, negación) | 2,86 | 1,30 |
| Notas sin errores críticos | 18/50 | 34/50 |

Comparación cara a cara en la misma visita: Mini fue mejor en 44, peor en 3 y empate en 3 (test de signos, p = 2,5e-10).

Prueba con el prompt SOAP de la aplicación sobre 12 visitas:

| Por nota | Qwen3.5-4B sin ajustar | Mini 0.1 | Mini 0.2 |
|---|---|---|---|
| Hechos no soportados | 0,75 | 0,17 | 0,25 |
| Omisiones | 2,42 | 0,50 | 0,25 |
| Errores críticos | 0,08 | 0,08 | 0,00 |
| Encabezados de plantilla correctos | 12/12 | 3/12 | 12/12 |

La segunda prueba es pequeña (12 visitas) y no se ha repetido con las 50 visitas usando el prompt de la aplicación.

## Requisitos de hardware

- RAM estimada para inferencia: aproximadamente 3,3 GB con la cuantización Q4_K_M.
- Almacenamiento: 2,8 GB para el fichero GGUF.
- Cabe en teléfonos de 6, 8 y 12 GB de RAM; probado en un iPhone 17 Pro (carga con 441 tensores).
- En equipos de sobremesa y portátiles, cualquier máquina con 4 GB o más de RAM disponible puede ejecutarlo en CPU.
- GPU: no se especifican requisitos; al ser GGUF de 4 bits, puede ejecutarse en CPU y también con offload parcial a GPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ElieScribeMD/scribemd-mini -c 8192 --temp 0.2 --top-p 0.9`), llama.rn para aplicaciones móviles; compatibilidad con endpoints no detallada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScribeMD Mini 0.2.1 | 4,3B | 8.192 tokens en el ejemplo de uso | Notas clínicas, on-device | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base) | 4,3B | no disponible | Propósito general | Apache-2.0 | Hugging Face |
| ScribeMD Mini 0.1 | 4,3B | no disponible | Notas clínicas, versión previa | Apache-2.0 | GGUF en Hugging Face |

La model card no compara con otros modelos de notas clínicas de terceros ni con el modelo en la nube de ScribeMD, que según el autor sigue siendo más preciso. No hay datos de benchmarks frente a alternativas externas en la información disponible.

## Limitaciones y advertencias

- No es un producto sanitario: el modelo redacta borradores y un clínico debe revisar cada nota antes de usarla.
- Entrenado con visitas de Estados Unidos en inglés; el rendimiento en francés, español, alemán, árabe y turco es inferior, y coreano y hebreo no están soportados.
- Las visitas muy largas (más de aproximadamente 5.800 tokens de transcripción) pueden alcanzar el límite de salida.
- La evaluación se hizo con un juez LLM, no con clínicos, lo que limita la validez clínica de los resultados.
- Riesgo de alucinación persistente: aunque reduce los hechos no soportados de 8,24 a 3,00 por nota, siguen apareciendo, incluidos errores críticos en 16 de 50 notas.
- No se ha comparado con el modelo en la nube de ScribeMD, que el autor considera más preciso.
- La prueba con el prompt de la aplicación se hizo sobre solo 12 visitas.
- Licencia Apache-2.0: permite uso comercial, pero no exime del cumplimiento de la normativa sanitaria aplicable (por ejemplo, marcado CE como dispositivo médico si se usa para decidir sobre pacientes).
- No hay datos publicados sobre sesgos demográficos ni sobre el comportamiento con acentos o dialectos distintos del estadounidense.
- El modelo espera un formato de prompt muy concreto; desviarse de él degrada la calidad y el cumplimiento de encabezados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElieScribeMD/MiniScribe1
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Aplicación ScribeMD: https://scribemd.ai
- llama.cpp: https://github.com/ggml-org/llama.cpp
