# jordo1369/family-school-hub

## Resumen

Family School Hub es una aplicación de escritorio de código abierto (MIT) desarrollada por Jordan Rash para padres con hijos en Oak Park and River Forest High School (OPRFHS) o en el distrito escolar Oak Park District 97. El repositorio de Hugging Face no aloja un modelo de IA entrenado, sino los binarios distribuibles de la aplicación (instaladores de macOS y Windows) y su documentación. La utilidad reúne en un panel local las calificaciones, tareas pendientes y su evolución, evitando cuentas y servicios en la nube.

La aplicación funciona sin conexión: todo el procesamiento ocurre en el ordenador del usuario y el proyecto declara explícitamente su carácter privado. Para las funciones que requieren IA, la aplicación integra el modelo Qwen3.5-4B (licencia Apache 2.0) ejecutado mediante el motor llama.cpp (MIT), según indica la propia model card.

La relevancia de este artefacto es limitada para el público de modelos de IA: se trata de un proyecto personal en versión temprana (0.5.2) sin métricas de rendimiento, benchmarks ni evaluación publicada. El tamaño del repositorio (5,7 GB) corresponde fundamentalmente a los instaladores empaquetados, no a pesos de un modelo propio. Para investigadores o desarrolladores interesados en integrar modelos en aplicaciones de escritorio, el caso ilustra un patrón de despliegue local con llama.cpp empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene un modelo de IA propio; la aplicación integra Qwen3.5-4B mediante llama.cpp) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | MIT (aplicacion); Apache 2.0 (modelo Qwen3.5-4B integrado); MIT (motor llama.cpp) |
| Formato de pesos | No disponible (el repositorio contiene instaladores .dmg y .exe) |

## Arquitectura y entrenamiento

No se trata de un modelo de IA: el repositorio `jordo1369/family-school-hub` publica una aplicación de escritorio para sistemas macOS (Apple Silicon, macOS 13 o superior) y Windows 10 u 11 de 64 bits. No existe información sobre arquitectura de red, datos de entrenamiento, número de tokens, técnicas de alineamiento (RLHF, DPO) ni procedimientos de fine-tuning propios.

La única referencia a arquitectura de modelo en la documentación es la dependencia declarada: la aplicación incluye el modelo Qwen3.5-4B bajo licencia Apache 2.0 y el motor de inferencia llama.cpp bajo licencia MIT, con sus respectivas licencias incluidas en el paquete. No se detalla cómo se utiliza este modelo (tarea concreta, prompts o cuantización aplicada).

## Capacidades

- Panel local de seguimiento académico: muestra calificaciones, tareas próximas a vencer y tendencias de las notas de los hijos.
- Ejecución totalmente local sin cuentas de usuario ni servicios en la nube para la lógica principal de la aplicación.
- Ejecución de inferencia con llama.cpp y el modelo Qwen3.5-4B integrado (capacidades específicas del modelo no detalladas en la documentación disponible).
- Integración prevista con portales escolares tipo Skyward o PowerSchool (mencionados como sistemas de los que procederían los datos; el método de integración no se detalla).
- No se documentan capacidades de visión, audio, tool calling ni agentes.

## Casos de uso

- Seguimiento de calificaciones parentales: un padre consulta desde su ordenador el estado de las notas de sus hijos en OPRFHS o District 97 con datos actualizados en un único panel.
- Detección de tareas pendientes: la aplicación destaca las tareas próximas a vencer para evitar olvidos durante la semana escolar.
- Análisis de evolución de notas: visualizar tendencias en las calificaciones a lo largo del curso para detectar asignaturas en riesgo.
- Despliegue en entornos sin conexión: al ejecutarse localmente y con llama.cpp integrado, permite uso sin acceso a Internet ni cuentas de terceros.
- Referencia de patrón de empaquetado: para desarrolladores que quieran distribuir una aplicación de escritorio con un modelo LLM pequeño empaquetado (Qwen3.5-4B + llama.cpp) como ejemplo de despliegue offline.
- Piloto de privacidad educativa: uso de una herramienta que minimiza la exposición de datos sensibles de menores al no enviar información a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Espacio en disco: aproximadamente 7 GB libres durante la instalación; la aplicación ocupa unos 3 GB después y el instalador puede eliminarse.
- macOS: chip Apple (M1 o superior), macOS 13 o superior; no funciona en Mac con procesador Intel.
- Windows: Windows 10 u 11 de 64 bits; requiere desbloquear el aviso "Windows protected your PC".
- GPU dedicadas: no se especifica requisito de GPU; al ejecutarse con llama.cpp, se asume uso de CPU o GPU integrada, pero no hay detalles.
- VRAM estimada: no disponible.
- Opciones de despliegue: instaladores nativos (.dmg para Mac de 2,9 GB y .exe para Windows de 2,8 GB).
- Latencia y throughput: no disponible; la model card indica que el primer inicio puede tardar "un minuto o dos".

## Comparativa con modelos similares

| Proyecto | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Family School Hub | Aplicacion de escritorio para padres | No aplica (integra Qwen3.5-4B) | No disponible | MIT | Instaladores en Hugging Face |
| Qwen3.5-4B | Modelo LLM | 4B (segun nombre) | No disponible | Apache 2.0 | Repositorio oficial del modelo |
| llama.cpp | Motor de inferencia | No aplica | No disponible | MIT | GitHub |

La comparación con otros modelos de IA no es aplicable al tratarse de una aplicación de escritorio. Se listan las dependencias declaradas para dar contexto.

## Limitaciones y advertencias

- Es un proyecto personal en versión temprana (0.5.2); el autor advierte explícitamente de que debe esperarse la aparición de problemas.
- La versión de Windows no ha sido probada en el ordenador real de ninguna familia según la documentación.
- El proyecto no está afiliado ni aprobado por OPRFHS, District 97, Google, Skyward ni PowerSchool; los datos deben verificarse siempre con la escuela.
- La aplicación no está firmada con certificado de pago, por lo que tanto macOS como Windows muestran advertencias de seguridad al ejecutarla.
- No funciona en Mac con procesador Intel.
- Las capacidades del modelo integrado (Qwen3.5-4B) para tareas concretas no se detallan, y no hay ningún benchmark publicado.
- El único idioma soportado declarado es el inglés.
- Los informes de problemas son públicos: no deben incluir nombres, notas, correos ni capturas del panel.
- Para uso en producción fuera del entorno escolar de OPFRHS/District 97, la aplicación no ofrece garantías ni integración documentada con otros sistemas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jordo1369/family-school-hub
- Código fuente y documentación: https://github.com/jordanmrash/family-school-hub
- Gestor de incidencias: https://github.com/jordanmrash/family-school-hub/issues/new/choose
- Licencia: https://github.com/jordanmrash/family-school-hub/blob/main/LICENSE
- Perfil del autor: https://github.com/jordanmrash
- Descarga Mac (.dmg): https://huggingface.co/jordo1369/family-school-hub/resolve/main/Family-School-Hub-Mac.dmg?download=true
- Descarga Windows (.exe): https://huggingface.co/jordo1369/family-school-hub/resolve/main/Family-School-Hub-Windows-Setup.exe?download=true
