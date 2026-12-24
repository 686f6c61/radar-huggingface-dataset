# brushpenbob/protoart-fold

## Resumen

ProtoArt Fold no es un modelo de inteligencia artificial, sino una aplicacion de escritorio para macOS distribuida a traves de un repositorio de Hugging Face. Desarrollada por el usuario brushpenbob bajo el proyecto theprotoart, permite personalizar los iconos de carpetas y aplicaciones del Mac con disenos propios o fotografias del usuario, sin cuentas, nube ni telemetria. El repositorio aloja el instalador `.dmg`, su suma de comprobacion SHA-256 y la firma de actualizaciones.

La ficha se incluye por completitud editorial, pero debe quedar claro que no hay arquitectura de red neuronal, parametros, ventana de contexto ni pesos que evaluar. El tamano del repositorio es de 0,0 GB, el pipeline no esta definido y los datos de idiomas no estan disponibles. La relevancia actual es limitada para desarrolladores e investigadores de IA: solo interesa como ejemplo de uso de Hugging Face como canal de distribucion de software de escritorio, no como artefacto de modelo.

El proyecto se publica bajo licencia Apache 2.0 y requiere un Mac con Apple Silicon (M1 o posterior) y macOS 11 Big Sur o superior. La aplicacion ocupa aproximadamente 10 MB y se ofrece de forma gratuita, con donaciones voluntarias mediante Buy Me a Coffee y PayPal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una aplicacion de escritorio en formato DMG) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio contiene un instalador `.dmg`, una suma SHA-256 y una firma) |

## Arquitectura y entrenamiento

No aplica. ProtoArt Fold es una utilidad nativa para macOS que manipula los iconos de carpetas y aplicaciones del sistema. El repositorio no contiene codigo fuente ni artefactos de entrenamiento; el codigo y las notas de version se alojan en GitHub (repositorio `theprotoart/protoart-fold`). No hay datos de tokens de entrenamiento, composicion de dataset, RLHF, DPO ni innovaciones tecnicas de inferencia.

La unica informacion tecnica verificable es la de distribucion: instalador `ProtoArt-Fold-0.1.2.dmg`, suma SHA-256 `73dbc5164268df0ae03cb297175a3ff5be2d1c0612eae3425d361d63bb0e525c`, firma propia de la aplicacion para comprobacion de actualizaciones y una lista de librerias de terceros en `THIRD_PARTY_NOTICES.md`.

## Capacidades

- Personalizacion de iconos de carpetas: arrastrar carpetas o anadir todas las del escritorio, elegir diseno y aplicar; permite restaurar el icono original.
- Ajuste de imagen: zoom y arrastre para recortar la zona visible o mostrar la imagen completa con un relleno difuminado.
- Personalizacion de iconos de aplicaciones desde una lista buscable de las aplicaciones instaladas.
- Galeria integrada de 16 disenos (atardeceres, lunares, rayas, ondas, anillos retro, degradados).
- Carga de imagenes propias en formatos JPG, PNG, WebP y HEIC.
- Deshacer, aplicar a todas, favoritos, atajos de teclado, modo claro y oscuro y actualizaciones dentro de la aplicacion.
- Procesamiento local: sin cuenta, sin nube y sin rastreo.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso

- Organizacion visual de proyectos en el escritorio: asignar iconos distintos a carpetas por tipo de proyecto para localizarlas de un vistazo en un Mac con Apple Silicon.
- Uniformizacion estetica de carpetas de trabajo: aplicar un mismo diseno a todas las carpetas del escritorio mediante la funcion de aplicar a todas.
- Personalizacion de iconos de aplicaciones: reestilizar iconos de la lista de Aplicaciones para crear una identidad visual coherente en el Dock.
- Uso de logotipos propios en carpetas: cargar un PNG o HEIC con el logo y elegir el relleno difuminado para que encaje en cualquier proporcion.
- Entornos con requisitos de privacidad: al no usar nube ni telemetria, resulta adecuado para equipos donde no se permite sincronizar artefactos visuales con servicios externos.
- Reversion rapida de cambios: usar la funcion de deshacer o de restaurar el icono original antes de entregar un equipo a otro usuario.
- Despliegue interno en parques de Macs: distribuir el DMG y verificar su integridad con la suma SHA-256 antes de instalar en varios equipos Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de IA, no existen metricas tipo MMLU, HumanEval o GSM8K. Como referencia operativa, el instalador ocupa aproximadamente 10 MB y la aplicacion requiere Apple Silicon y macOS 11 o superior; no se han publicado cifras de latencia ni de consumo de recursos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no hay inferencia de modelo).
- GPU recomendadas: no aplica. Requiere un Mac con chip Apple Silicon M1 o posterior.
- Compatibilidad con GPU de consumo: no aplica; no funciona en equipos Windows o Linux ni, segun la model card, en Macs con Intel.
- Version minima de sistema: macOS 11 Big Sur.
- Opciones de despliegue: instalacion manual del DMG arrastrando la aplicacion a Aplicaciones; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo.
- Espacio en disco: aproximadamente 10 MB.
- Nota de arranque: la aplicacion no esta notarizada por Apple, por lo que en el primer inicio hay que autorizarla desde Ajustes del Sistema, Privacidad y seguridad, Open Anyway (macOS 15 o posterior), o con clic derecho y Abrir en versiones anteriores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Criterio | ProtoArt Fold | Modelos comparables |
|---|---|---|
| Categoria | Aplicacion de escritorio para macOS | no disponible (no es un modelo de IA) |
| Parametros | no disponible | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento en benchmarks | no se han publicado | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Disponibilidad | Instalador DMG en Hugging Face; codigo en GitHub | no disponible |

No se identifican modelos comparables en la informacion disponible porque el artefacto no pertenece a ninguna categoria de modelo.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse ni desplegarse como tal; cualquier ficha de modelo basada en este repositorio carece de datos de arquitectura, parametros o contexto.
- Solo funciona en macOS con Apple Silicon (M1 o posterior) y macOS 11 o superior; no hay version para Intel, Windows, Linux ni movil.
- La aplicacion no esta notarizada por Apple, lo que exige una autorizacion manual en el primer arranque y puede quedar bloqueada por politicas de seguridad corporativas.
- Las actualizaciones se validan con una clave propia de la aplicacion, no con el mecanismo de notarizacion de Apple; conviene verificar la suma SHA-256 antes de instalar.
- La licencia Apache 2.0 permite uso comercial, pero las librerias de terceros incluidas tienen sus propias licencias recogidas en `THIRD_PARTY_NOTICES.md`, que deben revisarse antes de redistribuir.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma porque no existe componente de lenguaje natural.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no consta pipeline definido, por lo que no hay evidencia publica de uso ni de soporte activo.
- La model card incluye enlaces a donaciones (Buy Me a Coffee y PayPal) y una imagen con caracter decorativo; no afectan a la funcionalidad, pero conviene tratarlos como contenido promocional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/brushpenbob/protoart-fold
- Descargas y notas de version: https://github.com/theprotoart/protoart-fold/releases/latest
- Codigo fuente: https://github.com/theprotoart/protoart-fold
- Avisos de terceros: https://github.com/theprotoart/protoart-fold/blob/main/THIRD_PARTY_NOTICES.md
- Captura de pantalla: https://raw.githubusercontent.com/theprotoart/protoart-fold/main/docs/screenshots/main.png
- Buy Me a Coffee: https://www.buymeacoffee.com/theprotoarb
- PayPal: https://www.paypal.com/qrcodes/p2pqrc/UUTNQRKN2MEU8
