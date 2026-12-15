# barha/granite-switch-4.1-8b-security

## Resumen

Granite Switch 4.1 8B, security es un checkpoint que compone el modelo base ibm-granite/granite-4.1-8b con tres adaptadores aLoRA (adaptadores LoRA aplicados sobre la atención) para ofrecer, desde un único servidor vLLM, cuatro comportamientos distintos: chat general, comprobaciones de seguridad con Guardian, decisiones y clasificación de técnicas MITRE ATT&CK. El autor del empaquetado es el usuario barha, y los adaptadores provienen de las librerías oficiales de IBM (granitelib-guardian-r1.0 y granitelib-core-r1.0) y de una librería de seguridad de terceros (danielohayon/granitelib-security-r1.0).

La relevancia de este checkpoint radica en que evita desplegar cuatro modelos o cuatro servidores separados: un solo proceso vLLM atiende todas las tareas y selecciona el adaptador por petición mediante el campo `adapter_name` en `chat_template_kwargs`. Está orientado a equipos de seguridad que necesitan clasificar comandos y actividad sospechosa frente a técnicas MITRE ATT&CK, además de disponer de un chat de propósito general y de comprobaciones de contenido.

El modelo se publica bajo licencia Apache 2.0, igual que el modelo base y las tres librerías de adaptadores. No incluye entrada de voz (`asr_enabled: false`). El repositorio ocupa 18,0 GB, coherente con un modelo de 8B de parámetros en precisión completa más los adaptadores y artefactos de composición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Granite 4.1) con adaptadores aLoRA componibles |
| Parametros totales | 8B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión completa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El checkpoint no se entrena desde cero: se compone con la herramienta `granite-switch[compose]==0.1.1` a partir de un modelo base fijado a una revisión concreta (ibm-granite/granite-4.1-8b en `1504002`) y tres adaptadores aLoRA descargados también a revisiones fijas. Los adaptadores son: `guardian-core` (de ibm-granite/granitelib-guardian-r1.0, revisión `5802b88`), `decision` (de ibm-granite/granitelib-core-r1.0, revisión `b881a43`) y `mitre_attack_classification` (de danielohayon/granitelib-security-r1.0, revisión `17d750a`). El archivo BUILD.md del repositorio documenta el rango, los objetivos y el token de control de cada adaptador, y la carpeta `io_configs/` contiene el io.yaml de cada uno.

La innovación técnica principal es el mecanismo de conmutación de adaptadores en tiempo de inferencia: vLLM con los plugins de granite-switch sirve el directorio como un único modelo llamado `granite-switch` y enruta cada petición al adaptador indicado por nombre. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base o en los adaptadores.

## Capacidades

- Generación de texto conversacional mediante el adaptador de chat del modelo base.
- Comprobaciones de seguridad con `guardian-core`, orientadas a evaluar contenido y respuestas.
- Toma de decisiones con `decision`, que permite preguntar si unos comandos dados parecen actividad de atacante o administración rutinaria.
- Clasificación de técnicas MITRE ATT&CK con `mitre_attack_classification`: devuelve un objeto JSON con los campos `reasoning`, `technique_id` y `technique_name`.
- Razonamiento previo a la respuesta en el adaptador MITRE: el adaptador escribe su razonamiento antes de nombrar la técnica, por lo que una respuesta tarda varios segundos.
- Soporte de tool calling en el servidor vLLM, con `--enable-auto-tool-choice` y el parser `granite4`.
- Selección de adaptador por petición mediante `chat_template_kwargs` con la clave `adapter_name`.
- Capacidades multilingües: no disponible.
- Visión y audio: no disponibles; el checkpoint declara `asr_enabled: false`, sin entrada de voz.

## Casos de uso

- Triaje de comandos sospechosos en un SOC: se envía el comando o bloque de comandos al adaptador `mitre_attack_classification` con la pregunta predefinida de la model card y se obtiene el ID y el nombre de la técnica MITRE ATT&CK, lo que permite enlazar alertas con técnicas conocidas de forma automatizada.
- Distinción entre ataque y administración rutinaria: tras la clasificación MITRE, se consulta al adaptador `decision` si los mismos comandos parecen actividad de atacante o tareas administrativas, reduciendo falsos positivos antes de escalar una alerta.
- Filtrado de contenido con Guardian: el adaptador `guardian-core` se usa para comprobaciones de seguridad sobre entradas o salidas en un pipeline de moderación, aprovechando que comparte servidor con el resto de tareas.
- Asistente de seguridad conversacional: el modo chat del modelo base atiende preguntas multi-turno sobre procedimientos, interpretación de alertas o documentación interna, sin necesidad de un segundo despliegue.
- Enriquecimiento de alertas en pipelines SIEM/SOAR: mediante la API compatible con OpenAI de vLLM, un playbook envía los comandos capturados y recibe el JSON con `technique_id` y `technique_name` para etiquetar automáticamente los incidentes.
- Análisis de scripts de persistencia: comandos como la creación de tareas programadas (`schtasks /create ... /sc onlogon /ru SYSTEM`, el ejemplo de la model card) se clasifican para identificar la técnica asociada y documentar el hallazgo en informes.
- Evaluación de reglas de detección: los analistas pueden pasar comandos de prueba por el adaptador MITRE para contrastar si la técnica esperada coincide con la que devuelve el modelo, como apoyo a la validación de reglas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El autor indica que el modelo se probó en una única GPU A100 de 80 GB con la imagen `ghcr.io/generative-computing/granite-switch-decision:0.2.0-asr` (vLLM 0.30.0 con los plugins de granite-switch).
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 18,0 GB en safetensors, por lo que la carga en precisión completa requiere una GPU de gama alta (la prueba de referencia usó 80 GB).
- GPU recomendadas: A100 80 GB (configuración validada por el autor). No hay datos publicados para H100, RTX 4090 u otras.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ninguna prueba en GPU consumer.
- Opciones de despliegue: vLLM con los plugins de granite-switch (opción validada), servido con `--max-logprobs 256`, `--enable-auto-tool-choice` y `--tool-call-parser granite4`. No se documentan opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican cifras; la model card advierte de que el adaptador MITRE escribe razonamiento antes de la técnica y que una respuesta tarda varios segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| barha/granite-switch-4.1-8b-security | 8B | no disponible | Chat + Guardian + Decision + MITRE ATT&CK en un solo servidor | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| ibm-granite/granite-switch-4.1-8b | 8B | no disponible | Switch de adaptadores oficial de IBM (sin el adaptador MITRE de terceros) | Apache 2.0 | Hugging Face (modelo oficial) |
| ibm-granite/granite-4.1-8b | 8B | no disponible | Modelo base sin adaptadores | Apache 2.0 | Hugging Face (modelo oficial) |

La diferencia principal frente a granite-switch-4.1-8b es la inclusión del adaptador `mitre_attack_classification` procedente de una librería de terceros (danielohayon/granitelib-security-r1.0), que añade la clasificación MITRE ATT&CK al conjunto de tareas. Frente al modelo base, el checkpoint compuesto añade las capacidades de Guardian, Decision y MITRE sin cambiar el tamaño del modelo.

## Limitaciones y advertencias

- El adaptador MITRE nombra una técnica incluso para comandos de administración rutinaria: indica a qué técnica se parecen los comandos, no si constituyen un ataque. Para esa distinción debe consultarse el adaptador `decision`.
- Las respuestas del adaptador MITRE tardan varios segundos porque escribe razonamiento antes de la técnica; no es adecuado para flujos con requisitos estrictos de latencia.
- No hay datos publicados de benchmarks, idiomas soportados ni longitud de contexto; cualquier uso en producción debería validarse con pruebas propias.
- El checkpoint no incluye entrada de voz (`asr_enabled: false`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo día (15 de diciembre de 2026), por lo que carece de validación comunitaria.
- El recuento de parámetros no está verificado según la información de Hugging Face; el tamaño de 8B proviene del nombre del modelo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias y condiciones de las tres librerías de adaptadores de origen, en especial la de terceros (danielohayon/granitelib-security-r1.0).
- Riesgo de alucinación en la clasificación de técnicas: el modelo puede asignar un `technique_id` plausible pero incorrecto; se recomienda validación humana o contraste con reglas en alertas críticas.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barha/granite-switch-4.1-8b-security
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Librería Guardian: https://huggingface.co/ibm-granite/granitelib-guardian-r1.0/tree/5802b88ef1f9a71e7a33c9025a36b81f2671e58d/guardian-core
- Librería Core (adaptador decision): https://huggingface.co/ibm-granite/granitelib-core-r1.0/tree/b881a4371db7284beac66a658b0cadcd32b12977/decision
- Librería de seguridad (adaptador MITRE ATT&CK): https://huggingface.co/danielohayon/granitelib-security-r1.0/tree/17d750a266ea1fec4bd2967f998cc44c7e283f40/mitre_attack_classification
- Granite Switch 4.1 8B oficial: https://huggingface.co/ibm-granite/granite-switch-4.1-8b
- Imagen de servicio vLLM: ghcr.io/generative-computing/granite-switch-decision:0.2.0-asr
