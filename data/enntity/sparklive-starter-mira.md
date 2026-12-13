# Enntity/SparkLive-Starter-Mira

## Resumen

Mira es un avatar de arranque ("starter avatar") distribuido como paquete de recursos para SparkLive, la plataforma de avatares conversacionales del proyecto Enntity. No se trata de un modelo de lenguaje ni de un modelo generativo en sentido estricto: el repositorio contiene un retrato, 17 clips de movimiento y una voz de referencia con seis estados de animo, empaquetados para que una instalacion nueva de SparkLive tenga un avatar funcional antes de que el usuario cree el suyo.

El paquete se publica bajo licencia CC BY 4.0 y ocupa aproximadamente 0,1 GB. Su funcion es servir de ejemplo operativo y de material de prueba: el avatar se integra en el estudio de SparkLive, donde se le asigna una "mente" (un modelo de lenguaje externo) en el panel Mind y se invoca para mantener conversaciones con cara, voz y gestos.

La relevancia de esta ficha es acotada: no hay arquitectura de red neuronal descrita, ni parametros, ni contexto, ni benchmarks. El valor esta en documentar con precision que contiene el paquete, como se instala y que restricciones tiene su licencia, para que nadie lo confunda con un modelo de IA evaluable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete de recursos de avatar, no un modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende de la "mente" que se conecte en SparkLive) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (la voz de referencia no declara idioma) |
| Licencia | CC BY 4.0, con terminos adicionales de los modelos usados para generarla |
| Formato de pesos | no disponible; recursos en PNG, clips de video, audio y JSON (`manifest.json`, `sparkle.json`, `dynamic_pack/`) |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir. El repositorio es un pack de assets con una estructura fija: `identity/home.png` (retrato), `clips/` (17 clips de movimiento rodados: reposo, estados de animo y gestos), `voice/` (linea de referencia y seis estados de animo hablados), `bank/` (retrato, clips y voz compilados para el motor, que SparkLive copia en su sitio la primera vez que lista el avatar), `dynamic_pack/` (un clip de gesto en el formato propio del motor), `manifest.json` (descripcion del avatar para el estudio) y `sparkle.json` (tamano y SHA-256 de cada archivo, verificado en la instalacion).

Segun la model card, el retrato, el movimiento y la voz fueron generados, y la voz se sintetizo a partir de texto, no de la grabacion de una persona real. El archivo `LICENSE.md` del repo lista los modelos concretos empleados en cada parte; esos datos no se detallan en la informacion disponible. La integridad del paquete se garantiza mediante hashes SHA-256 declarados en `sparkle.json`.

## Capacidades

- Representacion visual de un avatar: retrato estatico y 17 clips de movimiento que cubren reposo, estados de animo y gestos.
- Voz sintetica con seis estados de animo hablados, generada a partir de texto.
- Integracion con el motor de SparkLive mediante el directorio `bank/` y el clip de gesto en `dynamic_pack/`.
- Conversacion: la capacidad de dialogo no reside en el paquete, sino en la "mente" que el usuario asigne en el panel Mind de SparkLive.
- Verificacion de integridad en la instalacion mediante los hashes de `sparkle.json`.
- No incluye tool calling, razonamiento multi-paso, vision por computador ni capacidades multilingues declaradas.

## Casos de uso

- Puesta en marcha de una instalacion nueva de SparkLive: tras ejecutar `./bin/sparklive install`, Mira aparece en la lista de avatares del estudio y permite probar el flujo completo (asignar mente, llamar, ver y oir) sin crear assets propios.
- Pruebas de integracion del motor de avatares: los 17 clips y los seis estados de animo de voz sirven para validar la reproduccion de gestos, la sincronizacion y el cambio de estado antes de producir un avatar definitivo.
- Desarrollo de la capa conversacional: al conectar distintos modelos de lenguaje en el panel Mind, Mira actua como interlocutor fijo y permite comparar respuestas manteniendo constante la parte visual y sonora.
- Docencia y demostraciones: al ser un avatar generado y no una persona real, es adecuado para talleres y charlas donde se muestra el funcionamiento de SparkLive sin exponer la imagen de nadie.
- Base para derivados: la licencia CC BY 4.0 permite modificar y redistribuir el paquete con atribucion a Enntity, de modo que un equipo puede partir de Mira para construir su propio avatar.
- Verificacion de despliegue: el comando `glitter install hf:Enntity/SparkLive-Starter-Mira --dir /path/to/state/avatars` permite instalar el avatar de forma aislada en un directorio de estado concreto, util en entornos de CI o contenedores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable con MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el paquete no ejecuta inferencia por si mismo.
- GPU recomendadas: no disponibles; el requisito real lo impone el modelo de lenguaje que se conecte como "mente" en SparkLive.
- Compatibilidad con GPU de consumo: no disponible por la misma razon.
- Almacenamiento: aproximadamente 0,1 GB para el repositorio completo.
- Opciones de despliegue: instalacion mediante `./bin/sparklive install` o `glitter install hf:Enntity/SparkLive-Starter-Mira --dir /path/to/state/avatars`; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada paquetes de avatares comparables de otros proyectos, ni se dispone de datos de parametros, contexto o rendimiento para establecer una comparacion tecnica.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento por si mismo; depende de una mente externa configurada en SparkLive.
- Ausencia total de datos tecnicos: no hay parametros, contexto, cuantizaciones ni benchmarks, por lo que no puede evaluarse como modelo de IA.
- Idiomas no declarados: la voz de referencia y los seis estados de animo no especifican idioma, lo que puede limitar su uso en produccion multilingue.
- Licencia con capas: aunque el paquete es CC BY 4.0, `LICENSE.md` indica que los terminos de los modelos usados para generar cada parte tambien aplican; es necesario revisarlos antes de un uso comercial.
- Atribucion obligatoria a Enntity en cualquier uso, modificacion o redistribucion.
- El avatar no representa a una persona real, pero su imagen y voz generadas pueden plantear cuestiones de transparencia si se presentan como humanas ante terceros.
- Verificar la integridad con `sparkle.json` tras la descarga, ya que el paquete se copia automaticamente al motor en la primera invocacion.
- Sin descargas ni likes en el momento de la consulta (0 y 0), lo que implica ausencia de validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Enntity/SparkLive-Starter-Mira
- Proyecto SparkLive: https://github.com/Enntity/sparklive
