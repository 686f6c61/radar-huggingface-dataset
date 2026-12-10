# dailybudget/dailybudget-advisor-v1-GGUF

## Resumen

DailyBudget advisor v1 es un modelo de lenguaje de 0,5 mil millones de parametros derivado de Qwen2.5-0.5B-Instruct mediante un ajuste fino con LoRA, publicado en formato GGUF (cuantizacion Q4_K_M) por el autor `dailybudget`. No es un modelo de proposito general: es un componente opcional de la aplicacion Android DailyBudget, cuyo unico cometido es redactar en lenguaje natural los hechos financieros que la propia aplicacion ya ha calculado. La premisa de diseno es que el modelo no hace aritmetica ni toma decisiones monetarias; solo transforma datos numericos precomputados en frases comprensibles.

El modelo esta pensado para ejecutarse completamente en el dispositivo, sin conexion a internet. La aplicacion no declara el permiso INTERNET y verifica el tamano y el hash SHA-256 del fichero GGUF en la importacion, de modo que la inferencia ocurre de forma local y aislada. Su tamano (398 MB) y su ventana de contexto heredada de Qwen2.5 lo hacen viable en telefonos de gama media mediante llama.cpp.

Es relevante como ejemplo de patron "small model on-device" para tareas acotadas: un LLM diminuto especializado en verbalizar resultados de un motor determinista, con licencia Apache-2.0 y trazabilidad criptografica del artefacto. No obstante, la informacion publica disponible es muy escasa: no hay datos de entrenamiento, benchmarks ni detalles del dataset LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens, segun la documentacion del modelo base) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`dailybudget-advisor-v1-q4_k_m.gguf`, 397.807.584 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only denso con normalizacion RMSNorm, activacion SwiGLU, embeddings RoPE y atencion con query/key/value biases, tal como define la familia Qwen2.5. Sobre ese modelo base se aplico un ajuste fino con LoRA orientado a una tarea concreta: explicar en palabras los hechos monetarios que calcula la aplicacion DailyBudget. El resultado se fusiono y se cuantizo a Q4_K_M para su distribucion como un unico fichero GGUF compatible con llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset LoRA, si hubo RLHF o DPO, ni sobre hiperparametros del ajuste. La model card no documenta innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de la cuantizacion y de la verificacion SHA-256 del artefacto en el momento de la importacion.

## Capacidades

- Generacion de texto conversacional en ingles para explicar cifras y hechos financieros precalculados.
- Reformulacion en lenguaje llano de datos numericos proporcionados por la aplicacion (no realiza calculo aritmetico propio).
- Ejecucion totalmente offline en el dispositivo mediante llama.cpp.
- Integracion con la aplicacion Android DailyBudget como asesor opcional ("Normal advisor").
- Verificacion de integridad del fichero por tamano y SHA-256 en la importacion.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Asesoria financiera personal dentro de la app DailyBudget: el motor de la aplicacion calcula saldos, presupuestos y gastos, y el modelo redacta la explicacion en lenguaje natural para el usuario. Es adecuado porque el modelo no necesita hacer aritmetica, solo verbalizar resultados ya validados.
- Explicacion de presupuestos diarios en movil sin conexion: al ejecutarse en local con llama.cpp y sin permiso INTERNET, permite ofrecer asistencia textual en contextos de conectividad nula o intermitente.
- Privacidad por diseno en finanzas personales: al no enviarse datos a ningun servidor, el modelo encaja en escenarios donde el usuario no quiere que sus cifras salgan del dispositivo.
- Prototipado de asistentes financieros embebidos: sirve como referencia para integrar un LLM de 0,5 B en una app Android con verificacion de integridad del artefacto.
- Verbalizacion de informes deterministas en otros dominios: el patron (motor calcula, modelo redacta) es reutilizable para resumenes de salud, energia o consumo domestico.
- Educacion financiera basica: el modelo puede transformar cifras de ahorro o gasto en frases explicativas para usuarios no tecnicos, siempre que los numeros los aporte el sistema.
- Evaluacion de tecnicas de cuantizacion Q4_K_M en dispositivos de gama media: util para medir latencia y consumo de memoria de un modelo de ~0,5 B en movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero GGUF Q4_K_M ocupa 398 MB; la inferencia en CPU requiere aproximadamente 0,5-1 GB de RAM libre segun el contexto y el backend.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) puede ejecutarlo con holgura, aunque el caso de uso previsto es CPU en Android.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM; tambien en CPU de movil.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); compatible con runtimes derivados que acepten GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DailyBudget advisor v1 | 494 M | no disponible (base: hasta 32.768) | Apache-2.0 | GGUF Q4_K_M | Ajuste LoRA especializado en verbalizar hechos financieros |
| Qwen2.5-0.5B-Instruct | 494 M | hasta 32.768 | Apache-2.0 | safetensors, GGUF | Modelo base de proposito general; no especializado |
| Qwen2.5-1.5B-Instruct | 1,5 B | hasta 32.768 | Apache-2.0 | safetensors, GGUF | Mayor capacidad general, mas consumo en movil |
| SmolLM2-360M-Instruct | 360 M | hasta 8.192 | Apache-2.0 | safetensors, GGUF | Alternativa pequena para on-device, sin especializacion financiera |

La comparativa se limita a caracteristicas publicas; no hay datos de rendimiento del modelo DailyBudget que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo especializado y de proposito muy acotado: no debe usarse como asesor financiero general ni para calculos; la aritmetica la realiza la aplicacion.
- Riesgo de alucinacion en cualquier cifra que no le sea proporcionada como hecho; el diseno mitiga esto porque el motor calcula los numeros, pero el texto generado puede introducir errores de formulacion.
- Solo soporta ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- No se documentan sesgos especificos, pero al derivar de Qwen2.5-0.5B-Instruct hereda los sesgos del modelo base y de sus datos de entrenamiento.
- Contexto efectivo no documentado para este ajuste; conviene no asumir la ventana completa del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre exactitud financiera; el uso en produccion deberia acompanarse de validacion de los numeros por el motor determinista.
- Un unico fichero GGUF Q4_K_M publicado: no hay variantes de cuantizacion alternativas ni pesos en safetensors del ajuste.
- El modelo se valida por hash SHA-256 en la app; cualquier modificacion del fichero sera rechazada en la importacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dailybudget/dailybudget-advisor-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Pagina de privacidad y prueba de hashes: https://dailybudget.dpdns.org/privacy#proof
