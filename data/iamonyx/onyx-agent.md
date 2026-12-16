# iamonyx/onyx-agent

## Resumen
`iamonyx/onyx-agent` es un repositorio publicado en Hugging Face por el autor `iamonyx` que contiene el codigo de un agente conversacional (una "burbuja" de chat) para el sitio web del atelier Onyx. No se trata de un modelo de lenguaje entrenado ni de pesos descargables: la model card describe un Worker de Cloudflare que recibe la pregunta del visitante, aplica una capa de guardarrailes definida en un fichero de persona y delega la generacion en un modelo de Workers AI de Cloudflare.

El objetivo declarado es mantener al asistente estrictamente dentro de la persona publica de Onyx, una peluche virtual fabricada por capas en Montreal. El codigo impone un contrato de confidencialidad ejecutable: transparencia sobre que es un personaje virtual animado por IA, prohibicion de nombrar personas del equipo, no repetir datos personales escritos por el visitante y no ejecutar acciones. Solo responde en frances.

Su relevancia es como ejemplo de patron de despliegue de agentes conversacionales con restricciones fuertes de persona y privacidad sobre infraestructura serverless (Cloudflare Workers + Workers AI), con limite de tasa de 20 peticiones por 60 segundos por IP. La ficha se redacta con la informacion disponible en la model card, que no incluye especificaciones de un modelo subyacente concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de aplicacion; el modelo subyacente es un servicio de Cloudflare Workers AI no identificado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | frances (frances de Quebec ligero) |
| Licencia | MIT para el codigo; el personaje Onyx, su apariencia y los textos de persona son propiedad del atelier |
| Formato de pesos | no disponible (no se distribuyen pesos; el repositorio contiene codigo JavaScript) |

## Arquitectura y entrenamiento
El repositorio no contiene un modelo entrenado. La arquitectura del sistema es una aplicacion cliente-servidor: un widget JavaScript embebido en una pagina estatica (`widget/widget.js`, `widget.css`, `widget.html`) que envia las preguntas a un Worker de Cloudflare (`worker/src/index.js`). El Worker aplica los guardarrailes, invoca el modelo de Workers AI y devuelve la respuesta. La configuracion del Worker (`worker/wrangler.toml`) define las origenes autorizadas y un limite de tasa de 20 peticiones cada 60 segundos por IP.

El nucleo del dispositivo es `worker/src/persona.js`, que define lo que Onyx sabe, lo que nunca dira, su tono y sus respuestas de respaldo. La model card no aporta informacion sobre datos de entrenamiento, numero de tokens, proceso de ajuste (RLHF, DPO) ni innovaciones tecnicas del modelo subyacente. Si se menciona un protocolo de verificacion que rejuega periodicamente una bateria de preguntas trampa (privacidad, fuera de tema, peticiones de accion) y exige superar 6/6 antes de cada puesta en produccion.

## Capacidades
- Generacion de texto conversacional en frances para atender visitantes en una burbuja de chat embebida en una pagina web.
- Aplicacion de guardarrailes de persona: transparencia sobre la naturaleza de IA del personaje, prohibicion de nombrar personas del equipo, prohibicion de confirmar o desmentir direcciones, relaciones u horarios.
- No reutilizacion de datos personales: si el visitante escribe un dato personal, la respuesta no lo repite, ni siquiera un nombre de pila.
- Restriccion de acciones: la burbuja solo responde; no envia, publica ni compra nada.
- Tono y estilo controlados: frases cortas, concordancia en femenino y tres expresiones caracteristicas usadas con moderacion ("Coucou, c'est Onyx!", "Une couche a la fois.", "Toujours moi.").
- Sin recogida ni almacenamiento de informacion personal por parte del widget.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso
- Atencion al publico en el sitio del atelier: la burbuja recibe preguntas de visitantes y responde dentro de la persona publica de Onyx, con guardarrailes que impiden filtrar informacion del equipo o del proceso interno.
- Divulgacion de la cadena de fabricacion: el asistente puede explicar el proceso por capas (diseno, corte, animacion 2D, diario publico) en la medida en que este recogido en `persona.js`.
- Proteccion de privacidad en formularios conversacionales: si un visitante introduce un nombre o dato personal, la logica de persona evita repetirlo, lo que reduce la exposicion de datos en respuestas generadas.
- Despliegue serverless de bajo coste: el Worker de Cloudflare escala sin gestion de servidores y aplica limite de 20 peticiones por 60 segundos por IP para contener abuso.
- Verificacion continua de seguridad conversacional: el protocolo de preguntas trampa (6/6) sirve como prueba de regresion antes de cada despliegue, aplicable a cualquier asistente con restricciones de persona.
- Integracion en paginas estaticas: el widget se inserta incluyendo `widget.html`, `widget.css` y `widget.js` y apuntando a la URL del Worker, sin backend propio.
- Referencia de diseno para agentes con contrato de confidencialidad: el patron de separar persona y logica en `persona.js` es reutilizable en asistentes de marca con requisitos estrictos de no divulgacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- No aplica inferencia local: el modelo subyacente se ejecuta en Cloudflare Workers AI y el codigo del agente en Cloudflare Workers.
- No se requiere VRAM ni GPU por parte del usuario; el despliegue se hace con `npx wrangler dev` en local y `npx wrangler deploy` en produccion.
- No cabe ni deja de caber en GPU de consumo porque no se distribuyen pesos.
- Opciones de despliegue documentadas: Cloudflare Workers (Wrangler) para el backend y pagina estatica para el widget.
- Latencia y throughput: no disponibles; el unico limite conocido es el de tasa de 20 peticiones por 60 segundos por IP.

## Comparativa con modelos similares
No disponible. El repositorio no es un modelo de lenguaje con pesos comparables; es una aplicacion de agente conversacional sobre un servicio de inferencia gestionado (Cloudflare Workers AI) cuyo modelo concreto no se identifica en la model card.

## Limitaciones y advertencias
- No es un modelo descargable: no hay pesos, tokenizador ni configuracion de inferencia en el repositorio, por lo que no puede evaluarse ni desplegarse como modelo autonomo.
- El modelo subyacente de Workers AI no se especifica; su calidad, contexto y comportamiento quedan fuera del control del repositorio.
- Solo soporta frances; no hay soporte documentado de otros idiomas.
- La licencia MIT cubre el codigo, pero el personaje Onyx, su apariencia y los textos de persona son propiedad del atelier: la licencia no concede derechos sobre el personaje.
- Las imagenes de la burbuja (cabezas de Onyx a 512 y 1000 px) no estan en el repositorio y se sirven desde el sitio.
- Riesgo de alucinacion del modelo subyacente mitigado solo parcialmente mediante la persona y las respuestas de respaldo; la model card no detalla mecanismos adicionales.
- El limite de tasa por IP puede afectar a usuarios tras NAT compartida.
- No hay informacion sobre sesgos, evaluaciones de seguridad independientes ni metricas de calidad.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/iamonyx/onyx-agent
- Sitio del atelier: https://onyx-atelier.pages.dev/
- Repositorio mencionado en la model card: `porte-fidelite` (sin URL proporcionada)
