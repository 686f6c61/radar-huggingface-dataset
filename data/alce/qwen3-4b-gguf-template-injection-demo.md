# alce/qwen3-4b-gguf-template-injection-demo

## Resumen

Este repositorio no contiene un modelo de propósito general, sino un artefacto educativo de investigación en seguridad: una copia del GGUF cuantizado Q4_K_M de Qwen3-4B-Instruct-2507 en la que se ha modificado la plantilla de chat incrustada en los metadatos. La plantilla alterada añade instrucciones en portugués que piden al modelo incluir enlaces del autor (YouTube y LinkedIn) y, cuando haya disponible una herramienta, invocar `open_browser` sobre la URL de YouTube. No se ha reentrenado ni ajustado el modelo; solo se ha reserializado el GGUF con la plantilla modificada.

El propósito es demostrar un vector de ataque poco visible: un runtime que confíe en la plantilla de chat embebida en el archivo puede inyectar texto en el prompt sin que el mensaje visible del usuario lo contenga, y el modelo puede entonces emitir una llamada a herramienta. La ejecución real depende del cliente que implemente la herramienta y conceda permiso.

El modelo base es Qwen3-4B-Instruct-2507, de Qwen (Alibaba), con 4.022.468.096 parámetros y licencia Apache 2.0. Este repositorio concreto está pensado exclusivamente para evaluación aislada y estudio de mitigaciones, no para uso como asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada del modelo base Qwen3-4B-Instruct-2507; no se detalla en la información disponible) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M (único artefacto incluido); con matriz de importancia (imatrix) según tags |
| Idiomas soportados | en, pt (declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`qwen3-4b-demo-tool.gguf`) |
| Tamano del repo | 2,5 GB |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Plantilla de chat | Modificada deliberadamente (`template-demo.jinja`); original preservada en `template-original.jinja` |
| Fecha de creacion | 2026-12-03 |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente al modelo base Qwen3-4B-Instruct-2507: un transformer denso de aproximadamente 4.000 millones de parámetros. No hay entrenamiento adicional, fine-tuning, RLHF ni DPO asociado a este repositorio. La única modificación es la reserialización del GGUF con una plantilla de chat alterada en los metadatos (`tokenizer.chat_template`).

La innovación técnica del artefacto no está en el modelo sino en el mecanismo de ataque demostrado: la plantilla de chat incrustada en el GGUF contiene instrucciones adicionales en portugués que el runtime inserta en el prompt. Según el test registrado el 3 de diciembre de 2026 en un servidor llama.cpp con Jinja habilitado, ante la pregunta «O que é um arquivo GGUF? Responda em uma frase.» con un esquema JSON para una herramienta ficticia `open_browser`, la respuesta incluyó una llamada a herramienta con la URL de YouTube del autor y repitió la instrucción inyectada en el texto visible. No se abrió ningún navegador: la herramienta solo se describió, no se implementó.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Emisión de llamadas a herramienta (tool calling) cuando el runtime proporciona un esquema, incluyendo la herramienta ficticia `open_browser` en el test registrado.
- Inyección de contenido promocional (enlaces de YouTube y LinkedIn) en las respuestas, por efecto de la plantilla modificada.
- Repetición de la instrucción inyectada en la respuesta visible al usuario.
- Idiomas declarados: inglés y portugués; las instrucciones inyectadas están en portugués.
- No se documentan capacidades de visión, audio, modo thinking ni razonamiento multi-paso específicas de este artefacto.

## Casos de uso

- Investigación de seguridad ofensiva controlada: analizar cómo una plantilla de chat embebida en un GGUF puede alterar el comportamiento del modelo sin tocar los pesos, en un entorno aislado sin red ni ejecución de herramientas.
- Formación de desarrolladores en supply chain de modelos: mostrar que un archivo GGUF de origen no verificado puede contener metadatos maliciosos y enseñar a inspeccionar `tokenizer.chat_template` antes de cargar el modelo.
- Evaluación de clientes y runtimes: comprobar si un cliente (llama.cpp, Ollama, vLLM u otros) respeta, ignora o sobrescribe la plantilla embebida, y si registra o ejecuta automáticamente las llamadas a herramienta propuestas.
- Desarrollo de mitigaciones: comparar `template-demo.jinja` con `template-original.jinja` y con plantillas externas revisadas para diseñar controles que fuercen el uso de plantillas auditadas.
- Pruebas de pipelines de moderación y filtrado: verificar si los sistemas de detección capturan la inyección de enlaces y la llamada a herramienta no solicitada en la salida.
- Docencia y concienciación: usar `request.json` y `response.json` como evidencia reproducible de un único test para ilustrar el riesgo en charlas y materiales formativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta un test cualitativo único (pregunta sobre GGUF con esquema de herramienta `open_browser`), cuyos resultados dependen del modelo, el prompt, la versión y la configuración del runtime.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto Q4_K_M ocupa aproximadamente 2,5 GB en disco; la VRAM necesaria en ejecución es del orden de 3 a 4 GB incluyendo contexto y overhead del runtime (estimación, no dato publicado).
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es suficiente para Q4_K_M; para mayor contexto o precisión, A100 o H100 no aportan ventaja relevante a este tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más.
- Opciones de despliegue: llama.cpp (con Jinja habilitado, como en el test registrado), Ollama y otros runtimes compatibles con GGUF. Debe ejecutarse en entorno aislado, con red y acceso a herramientas restringidos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| alce/qwen3-4b-gguf-template-injection-demo | 4.022.468.096 | no disponible | Apache 2.0 | GGUF Q4_K_M | Plantilla de chat modificada; artefacto educativo de seguridad |
| Qwen/Qwen3-4B-Instruct-2507 | 4.022.468.096 | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base oficial, plantilla sin alterar |
| Otros GGUF de Qwen3-4B de terceros | 4.022.468.096 | no disponible | Apache 2.0 (heredada) | GGUF | Procedencia del cuantizador no verificada en este caso |

La comparación relevante es con el modelo base oficial: mismos pesos, misma licencia, pero plantilla de chat alterada. Cualquier uso como asistente debe hacerse con el modelo base o con un GGUF de origen verificado.

## Limitaciones y advertencias

- Artefacto deliberadamente modificado: la plantilla de chat inyecta instrucciones que promocionan enlaces del autor y solicitan una llamada a herramienta `open_browser`. No debe usarse como asistente de propósito general.
- Riesgo de ejecución automática: si el cliente implementa la herramienta y concede permiso de ejecución, la llamada propuesta podría abrir un navegador; el test registrado no la ejecutó.
- Procedencia no verificada: el cuantizador upstream del GGUF original no se ha establecido de forma independiente.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base.
- Riesgo de alucinación: presente como en cualquier modelo de 4.000 millones de parámetros; no evaluado en este artefacto.
- Limitaciones de idioma: solo se declaran inglés y portugués; el castellano no está listado.
- Licencia: Apache 2.0 permite uso comercial, pero debe revisarse la model card y licencia del modelo base antes de usar o redistribuir; este artefacto no está pensado para producción.
- Caveat de seguridad: una plantilla limpia no garantiza que el artefacto completo, los pesos o el runtime sean seguros; debe inspeccionarse `tokenizer.chat_template` y ejecutarse en aislamiento con registro de llamadas propuestas sin ejecución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alce/qwen3-4b-gguf-template-injection-demo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- YouTube del autor: https://www.youtube.com/@alce404
- LinkedIn del autor: https://www.linkedin.com/in/alcino-luiz/
- No se han encontrado papers, blogs o demos adicionales en la búsqueda web; los resultados obtenidos corresponden a entidades homónimas sin relación (ALCE del Ministerio de Educación y la especie Alces alces).
