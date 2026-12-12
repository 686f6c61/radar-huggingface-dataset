# brushpenbob/protoart-dandelion

## Resumen

ProtoArt Dandelion no es un modelo de inteligencia artificial, sino una aplicacion de escritorio para macOS publicada bajo el identificador `brushpenbob/protoart-dandelion` en Hugging Face. Se trata de una utilidad de limpieza y mantenimiento del sistema (Smart Scan, Cleanup, Uninstaller, Space Lens, Large Files, Maintenance, Login Items y monitor de barra de menus) desarrollada en SwiftUI y distribuida como binario universal para Apple Silicon e Intel. El repositorio de Hugging Face no contiene pesos de modelo ni artefactos de aprendizaje automatico: su tamano es de 0,0 GB y no declara pipeline, idiomas ni parametros.

La relevancia de esta ficha es, por tanto, documental: sirve para dejar constancia de que el identificador corresponde a software de utilidad y no a un modelo de lenguaje, y para evitar que se catalogue erroneamente como tal en indices o pipelines automatizados. Cualquier evaluacion como modelo fundacional, de vision o multimodal carece de sentido con la informacion disponible.

No se dispone de arquitectura de red neuronal, numero de parametros, longitud de contexto ni datos de entrenamiento, ya que el artefacto no es un modelo entrenado. La licencia declarada es Apache-2.0 y el autor es el usuario `brushpenbob`, vinculado al proyecto theprotoart en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; aplicacion macOS en SwiftUI) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (distribucion como `.dmg` universal: Apple Silicon + Intel) |

## Arquitectura y entrenamiento

No aplica. El artefacto es una aplicacion nativa de macOS construida con SwiftUI, empaquetada como imagen de disco `ProtoArt-Dandelion-1.0.0-beta4.dmg` con soporte universal para Apple Silicon e Intel y requisito de macOS 14 o superior. No hay proceso de entrenamiento, dataset, RLHF ni DPO asociado.

La model card menciona medidas de seguridad propias de una aplicacion de escritorio: runtime endurecido (hardened runtime), proteccion de carpetas del sistema, eliminacion segura frente a enlaces simbolicos y 54 comprobaciones automatizadas incluidas en una auditoria de seguridad. La aplicacion declara no realizar conexiones de red ni telemetria.

## Capacidades

- Limpieza y ordenacion del sistema macOS mediante un modulo Smart Scan.
- Desinstalacion de aplicaciones y agrupacion de restos de aplicaciones eliminadas por fabricante y nombre de aplicacion.
- Analisis de uso de disco (Space Lens) y localizacion de archivos grandes (Large Files).
- Tareas de mantenimiento del sistema y gestion de elementos de inicio (Login Items).
- Monitor en la barra de menus.
- Ajuste de tipografia con dos modos: Clean (por defecto) y Retro (pantallas ambar).
- Funcionamiento sin conexiones de red ni telemetria.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, capacidades de agente ni soporte multilingue, al no ser un modelo de IA.

## Casos de uso

- Limpieza de disco en equipos macOS: el modulo Smart Scan identifica archivos prescindibles y el usuario revisa y confirma la eliminacion, reduciendo el espacio ocupado sin herramientas de terceros con telemetria.
- Desinstalacion completa de aplicaciones: el desinstalador elimina la aplicacion y agrupa los restos por fabricante, evitando dejar preferencias y cachés huerfanos.
- Auditoria de espacio: Space Lens y Large Files permiten localizar rapidamente los directorios y archivos que mas ocupan en un volumen, util en estaciones de trabajo con discos pequenos.
- Gestion de elementos de inicio: Login Items permite desactivar procesos que arrancan con el sistema y afectan al tiempo de arranque y al consumo en reposo.
- Mantenimiento preventivo: las tareas de Maintenance agrupan operaciones de limpieza de caches y verificaciones periodicas en un solo panel.
- Monitorizacion ligera: el monitor de barra de menus ofrece una vista rapida del estado del sistema sin abrir la aplicacion principal.
- Entornos con requisitos de privacidad: al no realizar conexiones de red ni telemetria, encaja en equipos donde no se permite software que envie datos a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de IA, no procede comparar con MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay inferencia de modelo.
- GPU recomendadas: no aplica; la aplicacion es nativa de macOS y no requiere GPU dedicada.
- Compatibilidad de hardware: binario universal para Apple Silicon e Intel.
- Requisito de sistema operativo: macOS 14 o superior.
- Opciones de despliegue: instalacion mediante el `.dmg` `ProtoArt-Dandelion-1.0.0-beta4.dmg` (SHA-256 `b6d9f93af414acd14d3e3ac9d5969e974c5b289e23884f1be1eefdab39eb2e5e`). No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No procede una comparativa con modelos de IA. Como referencia de categoria (utilidades de limpieza para macOS), no se dispone en la informacion proporcionada de datos verificables sobre alternativas comparables en parametros, contexto, rendimiento o licencia; se indica "no disponible".

## Limitaciones y advertencias

- El identificador de Hugging Face puede inducir a error: no es un modelo de IA, por lo que no debe indexarse en catalogos de modelos ni evaluarse con metricas de NLP.
- La version distribuida es `1.0.0-beta4`, es decir, software en fase beta.
- La aplicacion no esta notarizada; en el primer arranque requiere abrirla desde Ajustes del Sistema, Privacidad y Seguridad, con la opcion "Abrir de todos modos".
- Para limpiar datos de otras aplicaciones y eliminar aplicaciones instaladas por el administrador, el usuario debe conceder permisos de Acceso total al disco (Full Disk Access) y Gestion de aplicaciones (App Management), lo que amplia la superficie de riesgo si el binario no es de confianza.
- El SHA-256 publicado debe verificarse antes de la instalacion; la ausencia de notarizacion impide la validacion automatica por Gatekeeper.
- Aunque la model card declara ausencia de red y telemetria, esta afirmacion no se ha verificado de forma independiente en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial y modificacion con las obligaciones habituales de atribucion y aviso de cambios.
- No se dispone de informacion sobre sesgos, alucinacion ni limitaciones de contexto o idioma porque no aplican a este artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/brushpenbob/protoart-dandelion
- Codigo fuente, notas de version y auditoria de seguridad: https://github.com/theprotoart/protoart-dandelion
