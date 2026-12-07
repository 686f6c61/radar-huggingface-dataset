# ConwayResearch/woof-textfiller-4B-4bit-v2.1

## Resumen

woof-textfiller-4B-4bit-v2.1 es un modelo de lenguaje especializado en una tarea muy concreta: generar el texto que debe introducirse en un campo de formulario de un navegador, a partir del objetivo del usuario y del contexto de la pagina. Lo desarrolla ConwayResearch (el aviso de licencia menciona "Underdog" como entidad de atribucion) y se distribuye bajo licencia CC BY-NC 4.0, es decir, solo para uso no comercial salvo licencia aparte.

El modelo tiene 4.205.751.296 parametros (aproximadamente 4,2 mil millones) y se publica en formato de cuantizacion de 4 bits. La libreria declarada es MLX, lo que indica que esta pensado para ejecutarse en Apple Silicon, aunque el repositorio tambien incluye una variante en GGUF para runtimes compatibles. El tamano total del repositorio es de 5,1 GB.

Su relevancia es acotada pero clara: cubre el nicho de automatizacion de navegador (browser automation), donde un agente necesita rellenar campos de forma fiable a partir de lenguaje natural y del DOM de la pagina. No es un modelo de proposito general, sino un componente de un pipeline mayor. La model card no aporta informacion sobre arquitectura interna, contexto, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, presumiblemente; no confirmado en la model card) |
| Parametros totales | 4.205.751.296 (4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (variante 4bit); se distribuye en MLX y GGUF |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC 4.0 (uso no comercial; uso comercial requiere licencia aparte) |
| Formato de pesos | safetensors (via MLX) y GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Por el numero de parametros (4,2 B) y el ecosistema MLX, se trata presumiblemente de un transformer decoder-only, pero la model card no lo confirma ni especifica si usa atencion lineal, mezcla de expertos u otra variante. Tampoco se indica la longitud de contexto soportada.

Respecto al entrenamiento, la model card no publica el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. La unica pista sobre su especializacion es el tag `browser-automation` y la descripcion funcional: el modelo recibe el objetivo del usuario, el campo seleccionado y el contexto de la pagina, y devuelve el valor del campo como un objeto JSON de texto. La cuantizacion a 4 bits es el unico detalle tecnico de compresion documentado, y el autor advierte que los componentes upstream conservan sus licencias originales (se referencia un fichero LICENSE-APACHE).

## Capacidades

- Generacion de texto orientada a rellenar campos de formulario web a partir de un objetivo de usuario y contexto de pagina.
- Salida estructurada: devuelve el valor del campo como un objeto JSON de texto, lo que facilita su integracion en pipelines de automatizacion.
- Conversacional (tag `conversational`), pensado para interaccion dentro de un flujo de agente.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Relleno automatico de formularios web: el modelo recibe el objetivo del usuario y el contexto del DOM del campo seleccionado y devuelve el valor adecuado en JSON, lo que permite a un agente completar formularios de registro, contacto o checkout sin intervencion manual.
- Automatizacion de pruebas end-to-end: en pipelines de QA, puede generar valores de entrada realistas para campos de prueba a partir de una descripcion del escenario, reduciendo el mantenimiento de fixtures hardcodeados.
- Asistentes de navegador para accesibilidad: un usuario con dificultades motoras dicta su objetivo y el modelo propone el texto a introducir en el campo activo, delegando la escritura en el sistema.
- Relleno de campos en flujos de compra o reserva: dado el contexto de la pagina (producto, direccion, metodo de pago), genera los valores coherentes para cada campo del formulario de forma secuencial.
- Extraccion y volcado de datos estructurados: combinado con un orquestador, puede transformar informacion de contexto en valores JSON listos para enviar a una API de backoffice.
- Prototipado local en Apple Silicon: al distribuirse en MLX y 4 bits, permite probar el flujo completo de automatizacion en un Mac sin depender de servicios en la nube, util para desarrollo y demos internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,2 B de parametros en 4 bits, el peso ronda los 2,1-2,5 GB; el repositorio completo ocupa 5,1 GB (incluye MLX y GGUF). La VRAM necesaria para inferencia sera del orden de 3-4 GB, aunque no se confirma en la model card.
- GPU recomendadas: no disponible. El formato MLX esta orientado a Apple Silicon (memoria unificada de M1/M2/M3/M4); la variante GGUF puede ejecutarse en GPU NVIDIA o CPU mediante runtimes compatibles.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 6-8 GB de VRAM o en Mac con memoria unificada de 8 GB o mas, aunque el dato no esta confirmado oficialmente.
- Opciones de despliegue: runtime MLX en Apple Silicon; llama.cpp u Ollama para la variante GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Por tamano (4,2 B) podria situarse en la categoria de modelos pequenos de proposito general (por ejemplo, familias de 3-4 B), pero al ser un modelo especializado en relleno de campos de navegador y sin benchmarks publicados, la comparacion cuantitativa no es posible.

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| woof-textfiller-4B-4bit-v2.1 | 4,2 B | no disponible | CC BY-NC 4.0 | Relleno de campos web |
| Alternativas de proposito general de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin licencia separada (contacto indicado: license@conway.tech). Esto limita su uso en productos o servicios de pago.
- Modelo altamente especializado: no es un asistente general; su uso fuera del relleno de campos de navegador puede dar resultados pobres.
- Idiomas soportados no declarados: no hay garantia de comportamiento multilingue.
- Longitud de contexto no documentada: el rendimiento con paginas o contextos largos es incierto.
- Riesgo de alucinacion: como todo modelo generativo, puede producir valores de campo incorrectos o inventados; en produccion conviene validar la salida (formato JSON, restricciones del campo) antes de enviarla.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad.
- Componentes upstream con licencias propias (se menciona LICENSE-APACHE): es necesario revisar las obligaciones de atribucion y compatibilidad antes de redistribuir.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, lo que dificulta la evaluacion previa a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConwayResearch/woof-textfiller-4B-4bit-v2.1
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Contacto para licencia comercial: license@conway.tech
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
