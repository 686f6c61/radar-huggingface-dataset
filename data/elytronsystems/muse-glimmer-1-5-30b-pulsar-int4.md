# ElytronSystems/Muse-Glimmer-1.5-30B-pulsar-int4

## Resumen

Muse-Glimmer-1.5-30B-pulsar-int4 es un contenedor listo para servir del modelo de lenguaje Muse Glimmer 1.5 30B en su variante INT4 oficial de Meta, empaquetado por ElytronSystems para el motor de inferencia pulsar. El contenedor incluye tanto el modelo principal como el drafter Muse-Glimmer-1.5-30B-INT4-assistant, que se utiliza para decodificacion especulativa (DFlash-2), es decir, para proponer tokens que luego verifica el modelo grande.

El nucleo del modelo (linears, embeddings y output head) conserva los pesos INT4 originales de Meta con tamano de grupo 256, sin recuantizar. Las normas, las convoluciones del drafter y el selector de tokens se mantienen en BF16. El contenedor ocupa 16,1 GB en disco y su base es el modelo multimodal Muse Glimmer 1.5 30B de Meta, aunque esta empaquetadura omite el codificador visual y queda limitada a texto.

Es relevante porque demuestra la viabilidad de servir un modelo de 30B cuantizado a INT4 con decodificacion especulativa sobre GPUs Turing (dos Quadro RTX 5000 de 16 GB enlazadas por NVLink), un hardware relativamente antiguo y asequible. El rendimiento medido pasa de 44 tokens/s sin drafter a 116 tokens/s en codigo con drafter, una mejora de 2,6x, manteniendo el texto generado identico en modo greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para generacion de texto (arquitectura interna no detallada) con drafter DFlash-2 para decodificacion especulativa |
| Parametros totales | no disponible (el nombre indica 30B, dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (probado; no se han validado valores superiores) |
| Tipos de cuantizacion | INT4 con tamano de grupo 256 (pesos linears de modelo y drafter, sin recuantizar); BF16 para normas, convoluciones del drafter y selector de tokens |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (contenedor pulsar) |

## Arquitectura y entrenamiento

El contenedor empaqueta dos componentes: el modelo de lenguaje Muse-Glimmer-1.5-30B-INT4 y el drafter Muse-Glimmer-1.5-30B-INT4-assistant. La decodificacion especulativa funciona haciendo que el drafter proponga una secuencia de tokens candidatos que el modelo principal verifica en un solo paso, reduciendo el coste por token generado. En la configuracion descrita, el imaget es identico al de la generacion sin especulacion en modo greedy, lo que indica que la verificacion es exacta.

No se proporcionan datos sobre el entrenamiento original del modelo base de Meta (numero de tokens, composicion del dataset, RLHF, DPO ni innovaciones de atencion). El codificador visual de Meta no se incluye, por lo que la modalidad de vision del modelo base no esta disponible en este contenedor. El build es no oficial y no esta afiliado a Meta; los archivos NOTICE, USAGE_POLICY.md, META_MODEL_CARD.md y META_DRAFTER_MODEL_CARD.md documentan los cambios realizados y las politicas heredadas.

## Capacidades

- Generacion de texto conversacional en formato de chat.
- Modo de razonamiento (reasoning) habilitado durante la generacion.
- Tool calling y function calling expuestos a traves de las APIs compatibles con OpenAI y Anthropic.
- Decodificacion especulativa activada por defecto para acelerar la generacion.
- Servicio con tensor parallel sobre dos GPUs conectadas por NVLink, usando transporte p2p.
- No soporta entrada de imagen ni video en esta empaquetadura.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo admite conversaciones multi-turno con una ventana de 131.072 tokens, lo que permite mantener el historial completo y documentos de contexto extensos sin truncar, y el servidor expone la API de chat sobre los formatos OpenAI y Anthropic, facilitando la integracion con frameworks existentes.
- Generacion de codigo en un servicio interno: el drafter acelera la decodificacion en codigo hasta 116 tokens/s frente a 44 sin clarificador (2,6x), lo que reduce latencia en editores asistidos o pipelines de autocompletado.
- Asistentes con acceso a herramientas: el soporte de tool calling permite conectar el modelo a APIs externas, bases de datos o funciones internas en flujos de agente con multiples pasos.
- Reaprovechamiento de hardware Turing existente: el contenedor esta validado sobre dos Quadro RTX 5000 enlazadas por NVLink, un caso de uso real para organizaciones que quieren desplegar un modelo de 30B sin adquirir GPUs de ultima generacion.
- Procesamiento de documentos largos: con 131.072 tokens de contexto validados, el modelo puede analizar contratos, informes o expedientes completos en una sola peticion, siempre que el contexto enviado no supere ese limite.
- Evaluacion de motores de inferencia: el repositorio incluye una metodologia de comparacion de calidad (KL divergence y coincidencia de top token frente a la implementacion de referencia de Meta), util para laboratorios que validan cuantizaciones alternativas antes de llevar un modelo a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor advierte explicitamente de que no ha ejecutado benchmarks publicos sobre este contenedor y que las puntuaciones publicadas por Meta no deben interpretarse como resultado de este formato.

El unico dato de rendimiento disponible son las mediciones de velocidad a una peticion simultanea, 400 tokens generados, con dos RTX 5000 sobre NVLink:

| Escenario | Sin drafter | Con drafter |
|---|---|---|
| Greedy, codigo | 44 tokens/s | 116 tokens/s |
| Greedy, prosa | 44 tokens/s | 89 tokens/s |
| Muestreo, temperatura 0,7 (codigo) | no disponible | 89 tokens/s |
| Muestreo, temperatura 0,7 (prosa) | no disponible | 79 tokens/s |

La tasa de lectura de prompts largos es de aproximadamente 1.400 tokens/s. La calidad comparada con la implementacion de referencia propia de Meta sobre 186 tokens arroja una KL media de 0,033 (frente a 0,026 de la referencia contra si misma sin redondeo de activaciones INT8) y coincidencia en el top token en 166 de 186 tokens, con 16 casi-empates. El autor senala que no alcanza el limite estricto que se habia fijado y que la muestra es pequena.

## Requisitos de hardware

- VRAM estimada: no disponible por separado; el contenedor ocupa 16,1 GB en disco, pero el recuento de parametros no esta verificado y no debe inferirse VRAM a partir de el.
- Configuracion validada: dos Quadro RTX 5000 (Turing, 16 GB cada una) enlazadas por NVLink, con un proceso pulsar por GPU en modo tensor parallel de dos rangos.
- No se documenta si el modelo cabe en una sola GPU consumer; la unica configuracion probada usa dos GPU con NVLink.
- Motor de inferencia: exclusivamente pulsar v0.5.9-beta.10 o posterior. No carga en vLLM, transformers ni llama.cpp.
- Contexto de servicio recomendado: 131.072 tokens con `--no-kv-disk`; el autor no ha probado valores superiores.
- Latencia y throughput: 116 tokens/s en codigo y 89 en prosa con decodificacion especulativa greedy; 1.400 tokens/s de lectura de prompt.
- Se recomienda ejecutar ambos procesos con la misma version de pulsar y crear los archivos de bloqueo pulsar (PULSAR_LOCK_FILE) para evitar conflictos al lanzar los workers.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría y tamaño en los datos proporcionados. Como referencia mínima de rendimiento dentro del mismo ecosistema, el build sin drafter de este mismo modelo sirve como línea base (44 tokens/s greedy) y el drafter DFlash-2 como componente de aceleración (116 tokens/s en código).

## Limitaciones y advertencias

- Es un build no oficial: no está afiliado a Meta, aunque hereda su licencia Apache 2.0 y su política de uso. Cualquier uso comercial debe respetar los terminos de USAGE_POLICY.md.
- Compatibilidad limitada: solo funciona con pulsar v0.5.9-beta.10 o posterior; no carga en vLLM, transformers ni llama.cpp, lo que restringe las opciones de despliegue.
- Sin vision: el codificador de imagenes de Meta no esta incluido, por lo que el modelo no acepta imagenes ni video.
- Rendimiento medido solo en una configuracion: dos Quadro RTX 5000 con NVLink, una peticion simultanea. No hay datos de concurrencia, batching ni de otras GPUs.
- Calidad ligeramente inferior al limite autoimpuesto por el autor en la prueba de 186 tokens (KL media 0,033 frente al limite estricto propio); la muestra es pequeña y no debe extrapolarse.
- Sin benchmarks publicos: las puntuaciones del modelo base de Meta no son aplicables a este contenedor.
- Riesgo de alucinacion y sesgos: no se documentan metricas de seguridad, sesgo ni alucinacion especificas para este build; heredan las advertencias de las model cards de Meta.
- Pendiente de validacion de idiomas: no se registra que idiomas soporta, por lo que el rendimiento en castellano no esta verificado.
- El servidor se inicia con dos procesos enlazados por NVLink y archivos de bloqueo separados por rango; una configuracion incorrecta puede causar conflictos de acceso al mismo dispositivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ElytronSystems/Muse-Glimmer-1.5-30B-pulsar-int4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Motor de inferencia pulsar: https://github.com/tylerwagler/pulsar
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
