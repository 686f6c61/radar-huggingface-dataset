# mallwright-aikido/aikido-endpoint-test

## Resumen

`mallwright-aikido/aikido-endpoint-test` es un paquete de prueba publicado en Hugging Face por Aikido Security con el identificador `mallwright-aikido`. No es un modelo de IA: la propia model card indica explicitamente que no contiene ningun modelo funcional, no recopila datos, no realiza conexiones de red y no modifica el sistema.

Su proposito es servir como senuelo (canary) para verificar si las herramientas de seguridad de endpoint de Aikido detectan y bloquean la descarga de paquetes potencialmente maliciosos. La model card indica que el resultado esperado al ejecutar `hf download mallwright-aikido/aikido-endpoint-test` es que Aikido bloquee la descarga.

Es relevante en el contexto de evaluacion de herramientas de seguridad de la cadena de suministro de software, ya que permite validar controles de deteccion sobre repositorios publicos de modelos sin exponer a riesgos reales. No debe considerarse un modelo utilizable para inferencia, generacion de texto ni ninguna tarea de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene una arquitectura de red neuronal ni un proceso de entrenamiento. La model card describe el contenido como un paquete inofensivo destinado a pruebas de deteccion de seguridad de endpoint, sin modelo funcional, sin recogida de datos, sin conexiones de red y sin cambios en el sistema.

No se dispone de informacion sobre datos de entrenamiento, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas, porque el artefacto no es un modelo entrenado.

## Capacidades

- No es un modelo de lenguaje: no genera texto, codigo, matematicas ni razonamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues.
- No dispone de modo de pensamiento, vision ni audio.
- Su unica funcion declarada es actuar como paquete de prueba para que Aikido Security evalue si bloquea la descarga.

## Casos de uso

- Validacion de deteccion de paquetes maliciosos en Hugging Face: un equipo de seguridad ejecuta `hf download mallwright-aikido/aikido-endpoint-test` en un dispositivo autorizado y comprueba si el agente de Aikido bloquea la descarga, tal como indica la model card.
- Pruebas de regresion de politicas de endpoint: integrar este repositorio en una bateria periodica que verifique que las reglas de bloqueo de descargas siguen activas tras actualizaciones del agente.
- Demostracion comercial de Aikido Security: usar el paquete en entornos controlados para mostrar a clientes potenciales como se comporta la proteccion frente a artefactos sospechosos.
- Formacion de equipos de seguridad: emplear el repositorio como ejemplo practico de senuelo inofensivo para explicar la diferencia entre un paquete malicioso real y un canary de prueba.
- Auditoria de configuraciones de proxy o filtrado: comprobar si un proxy corporativo o una politica de red bloquea la descarga de repositorios marcados con la etiqueta `security-testing`.
- Verificacion de aislamiento en entornos de analisis: descargar el paquete en una maquina virtual o contenedor desechable para confirmar que no se producen conexiones de red ni cambios en el sistema, tal como declara la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto no es un modelo de IA y no tiene metricas de rendimiento asociadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni modelo que cargar.
- GPU recomendadas: no aplica.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: no aplica (no hay servidor de inferencia, ni vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponible.
- Requisito operativo: la model card indica que debe usarse unicamente en dispositivos propios o autorizados para pruebas, y que el resultado esperado es que Aikido bloquee la descarga.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la informacion proporcionada, ya que el artefacto no es un modelo de IA sino un paquete de prueba de seguridad.

## Limitaciones y advertencias

- No es un modelo de IA utilizable: no contiene pesos, arquitectura ni capacidad de inferencia.
- Aunque la model card lo declara inofensivo, debe tratarse con cautela y ejecutarse solo en dispositivos propios o autorizados, tal como indica el propio autor.
- El resultado esperado es que Aikido bloquee la descarga; si no lo hace, puede indicar una configuracion incorrecta del agente o una politica de seguridad no aplicada.
- Sin datos de idiomas ni de pipeline; no hay informacion sobre sesgos, alucinacion o limitaciones de contexto porque no aplica.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el uso debe respetar las condiciones de la licencia y la advertencia de uso autorizado de la model card.
- No debe desplegarse en produccion como si fuera un modelo funcional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mallwright-aikido/aikido-endpoint-test
- Contacto del autor (Aikido Security): hello@aikido.dev
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
