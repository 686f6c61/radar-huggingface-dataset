# azar-dev/az-agent

## Resumen

Az-Agent es una aplicación Android (APK) distribuida a través de Hugging Face por el desarrollador azar-dev, que actúa como puente de control para que un agente de IA externo pueda operar un teléfono Android. No es un modelo de lenguaje ni una red neuronal: es una herramienta de automatización móvil que expone capacidades de control del dispositivo (pulsaciones, deslizamientos, entrada de texto, capturas de pantalla y navegación dentro de aplicaciones) a un agente de IA que se ejecuta en local o en la nube. El paquete incluye un "control pack" que el agente carga para emitir comandos sobre el dispositivo.

El proyecto se apoya en el servicio de accesibilidad de Android para las interacciones de interfaz y, opcionalmente, en Shizuku o root para llamadas de nivel de sistema. La comunicación entre el agente y el dispositivo viaja cifrada con AES-256-GCM y claves derivadas en el propio terminal, de modo que el servidor de retransmisión solo ve texto cifrado. Está pensado para desarrolladores que quieran conectar modelos locales o en la nube a un teléfono real sin depender de APIs propietarias de terceros.

Es relevante en el contexto de los agentes móviles, donde la mayoría de soluciones exigen cuentas, servicios en la nube o dispositivos dedicados. Az-Agent apuesta por la ejecución en el propio hardware del usuario, sin registro ni identificadores, con builds separados en inglés y chino. El repositorio ocupa 0,1 GB y el APK pesa unos 9,9 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (aplicación Android, no es un modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | other (closed-source freeware, © 2026 Azar) |
| Formato de pesos | APK (Android), ZIP para el control pack |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de una aplicación Android empaquetada como APK que actúa como capa de control. La interacción con el dispositivo se realiza mediante el servicio de accesibilidad de Android para acciones de interfaz (pulsaciones, deslizamientos, entrada de texto, capturas de pantalla y navegación dentro de apps) y, de forma opcional, mediante Shizuku o root para invocaciones de nivel de sistema. El paquete de control (`az-agent-control-pack.zip`, 41.129 B) es el artefacto que el agente de IA carga para emitir comandos, y según la model card "se carga en segundos" antes de empezar a recibir instrucciones.

En el plano de seguridad, los payloads de comando usan AES-256-GCM con claves derivadas en el dispositivo, y el servidor de retransmisión solo ve ciphertext. La release está vinculada a un certificado de firma: un paquete re-firmado con otra clave es rechazado. No se documentan datos de entrenamiento, número de tokens ni técnicas de RLHF/DPO porque no aplica a este tipo de artefacto.

## Capacidades

- Control real del dispositivo: pulsaciones, deslizamientos, entrada de texto, capturas de pantalla y navegación dentro de aplicaciones.
- Llamadas de nivel de sistema mediante Shizuku o root, una vez concedidos los permisos.
- Conexión con cualquier agente de IA: exportación del control pack integrado a un modelo local o a un agente en la nube.
- Canal de comunicación cifrado de extremo a extremo con AES-256-GCM y claves derivadas en el dispositivo.
- Sin cuenta ni identificadores: no hay registro, huella de dispositivo ni SDK publicitario.
- Builds localizados en inglés y en chino.
- Compatibilidad con Android 8.0 o superior en arquitectura arm64.

## Casos de uso

- Automatización de tareas repetitivas en el propio teléfono: un agente conectado al control pack puede encadenar pulsaciones y entradas de texto para tareas como rellenar formularios o navegar menús de forma desatendida, aprovechando el servicio de accesibilidad.
- Pruebas de interfaz en dispositivos reales: desarrolladores que quieran que un agente recorra flujos de una app, tome capturas y valide estados sin escribir scripts de UI Automator.
- Asistentes personales locales: conectar un modelo que corre en el propio teléfono o en la red local para que ejecute comandos de alto nivel sobre el dispositivo, manteniendo los datos en el hardware del usuario.
- Investigación en agentes móviles: usar el control pack como entorno controlado para evaluar la capacidad de un LLM de planificar y ejecutar acciones multi-paso sobre Android.
- Automatización con permisos elevados: tareas que requieren llamadas de sistema (por ejemplo, ajustes o gestión de apps) mediante Shizuku o root, con la comodidad de que el agente las invoque a través de la app.
- Despliegue en entornos con requisitos de privacidad: al no haber cuenta ni huella de dispositivo y usar cifrado extremo a extremo, encaja en escenarios donde no se quiere enviar datos del terminal a servicios de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivo Android 8.0 o superior con arquitectura arm64.
- Tamaño del APK: aproximadamente 9,9 MiB; el control pack ZIP ocupa 41.129 B.
- Permisos: servicio de accesibilidad para control de interfaz; Shizuku o root opcionales para llamadas de sistema.
- No requiere GPU dedicada ni VRAM: la inferencia del agente de IA se ejecuta fuera de la app (modelo local o en la nube).
- Opciones de despliegue: instalación directa del APK en el teléfono; conexión del agente mediante el control pack y las credenciales (device ID y access key) que muestra la app.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Control de dispositivo | Licencia | Idiomas |
|---|---|---|---|---|
| Az-Agent | App Android + control pack | Accesibilidad + Shizuku/root | other (freeware cerrado) | en, zh |
| Appium / UI Automator | Frameworks de pruebas | Accesibilidad / instrumentación | open source | multi |
| Automatizadores propietarios en la nube | Servicio gestionado | Varía | propietaria | multi |

No se dispone de datos de rendimiento comparables publicados para Az-Agent frente a estas alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona por sí mismo; depende del agente de IA externo que se le conecte.
- Solo funciona en Android 8.0+ arm64; no hay soporte documentado para iOS ni otras plataformas.
- Las capacidades de nivel de sistema requieren Shizuku o root, lo que implica riesgos de seguridad y puede no estar disponible en todos los dispositivos.
- Licencia "other" y software cerrado: es freeware, pero no open source; conviene revisar los términos antes de uso comercial.
- El autor restringe el uso a dispositivos propios o autorizados; el uso en dispositivos ajenos queda prohibido por la model card.
- Riesgo de alucinación y de acciones erróneas: al tratarse de un agente que opera un dispositivo real, un comando mal planificado puede tener efectos no deseados; se recomienda supervisión.
- Sin datos publicados de benchmarks, latencia ni throughput; no hay evidencia independiente de robustez en producción.
- Idiomas limitados a inglés y chino en las builds publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/azar-dev/az-agent
- Página de descarga: https://azar-dev-az-agent.static.hf.space
- Sitio oficial: https://az-agent.pages.dev
- Mirror en Gitee: https://gitee.com/accdddwwww/az-agent
- APK inglés v1.11.32: https://huggingface.co/azar-dev/az-agent/resolve/main/az-agent-1.11.32-english.apk
- APK chino v1.11.30: https://huggingface.co/azar-dev/az-agent/resolve/main/az-agent-1.11.30-chinese.apk
- Control pack: https://huggingface.co/azar-dev/az-agent/resolve/main/az-agent-control-pack.zip
