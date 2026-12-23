# MrKingLollipop/noca-macos-stuck-apps

## Resumen

Este repositorio no contiene un modelo de IA, sino un parche no oficial para el controlador de ordenador de NVIDIA NOCA (NVIDIA Omniverse Computer Agent), una herramienta de "computer use" que permite a agentes de IA interactuar con aplicaciones de escritorio mediante la API de accesibilidad de macOS. El parche lo publica el usuario MrKingLollipop bajo licencia Apache 2.0 y corrige un problema concreto: en macOS, una sola aplicación que no responde a las peticiones de Accessibility puede consumir todo el tiempo de una solicitud de NOCA, provocando fallos en las capturas de pantalla (HTTP 500) y la pérdida de las entradas de texto en la lista de ventanas.

El problema afecta a procesos en segundo plano de Safari y Mail que se quedan colgados, y NVIDIA lo tiene registrado en el issue 71 del repositorio oficial. El parche introduce límites de tiempo por aplicación (250 ms con reintentos de hasta 1 segundo, usando como máximo la mitad del tiempo restante de la solicitud), prioriza la aplicación en primer plano, omite las aplicaciones que rechazan peticiones de accesibilidad (salvo que NOCA haya perdido el permiso) y limita a 1 segundo la comprobación de foco de teclado durante las capturas.

Es relevante para desarrolladores que despliegan agentes de computer use en macOS, porque convierte un fallo bloqueante en un comportamiento degradado controlado: las capturas pasan de fallar con HTTP 500 a completarse en 0,7-1,0 s, y la lista de ventanas de ~10 s sin texto a 4,4 s con texto incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (parche de software, no modelo de IA) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; se distribuye como archivo `.patch` (SHA-256 `43324e2a92d0901e073b12f68d63c73dfde2089f43ce84bf33e90fd48f1fe7b3`) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un parche de código fuente sobre tres archivos del controlador de ordenador de NVIDIA NOCA, aplicable sobre la rama `v0.0.2` del repositorio oficial. Los tres archivos modificados son los mismos entre `v0.0.1` y `v0.0.2`, según indica el autor.

Los cambios técnicos son de gestión de tiempos y priorización: las capturas de pantalla dejan de esperar al escaneo de accesibilidad; el escaneo completo asigna 250 ms por aplicación y reintenta las lentas hasta 1 segundo, consumiendo como máximo la mitad del tiempo restante de la solicitud; se procesa primero la aplicación en primer plano; se omiten las aplicaciones que rechazan peticiones de accesibilidad (salvo pérdida de permisos de NOCA); y la comprobación de foco de teclado durante la captura se limita a 1 segundo o a un cuarto del tiempo restante si es menor.

El parche fue escrito con ayuda de IA (Codex y Claude) y probado en un Mac real. La compilación requiere un Mac con Apple silicon, `git`, `uv` y Python 3.12.16, y no se ofrece binario precompilado: hay que clonar NOCA en la rama `v0.0.2`, aplicar el parche y ejecutar el script de compilación del controlador.

## Capacidades

- Corrige el bloqueo de capturas de pantalla en macOS cuando hay aplicaciones colgadas en peticiones de Accessibility.
- Mantiene las entradas de texto en la lista de ventanas bajo condiciones de bloqueo.
- Prioriza la aplicación en primer plano en el escaneo de accesibilidad.
- Omite aplicaciones que rechazan peticiones de accesibilidad sin perder el permiso global de NOCA.
- Limita el tiempo de la comprobación de foco de teclado durante las capturas.
- Registra una advertencia en el log de NOCA cuando se omiten aplicaciones (aunque la respuesta no lo indica).
- Compatible con el uso del controlador parcheado desde OpenCode: el autor verificó que escribió una línea en TextEdit y sumó dos números en Calculator.
- No incluye capacidades de generación de texto, visión, tool calling ni multilingüismo propias: esas funciones dependen del agente NOCA y del modelo que lo acompañe.

## Casos de uso

- Agentes de computer use en macOS en producción: el parche evita que un proceso colgado de Safari o Mail bloquee las capturas y deje al agente sin observabilidad; las capturas pasan de HTTP 500 a completarse en 0,7-1,0 s.
- Automatización de escritorio con NOCA en entornos con muchas aplicaciones abiertas: la lista de ventanas sigue devolviendo texto en 4,4 s incluso con cuatro procesos `com.apple.WebKit.WebContent` colgados.
- Integración con entornos de desarrollo agénticos como OpenCode: el controlador parcheado puede ejecutar acciones concretas (escribir en TextEdit, operar Calculator) desde un agente externo.
- Diagnóstico y monitorización de aplicaciones lentas: el log de advertencias permite detectar qué aplicaciones se están omitiendo durante el escaneo de accesibilidad.
- Desarrollo y pruebas de controladores de accesibilidad en macOS: el parche sirve como referencia de cómo acotar tiempos por aplicación y priorizar el foco sin romper la suite de tests (867 ejecutados, 866 superados, 1 omitido).
- Despliegue en flotas de Mac con Apple silicon: al compilarse localmente con `uv` y Python 3.12.16, se puede firmar con un certificado de Apple Development para conservar los permisos de Accessibility y Screen Recording entre reconstrucciones.

## Benchmarks y rendimiento

Mediciones del autor en un Mac con M5 Max y macOS 27.2.1, con cuatro procesos `com.apple.WebKit.WebContent` colgados (tres de Safari, uno de Mail). "Antes" corresponde a la build v0.0.1 de NVIDIA; "después" es v0.0.2 con el parche.

| Operación | Antes | Después |
|---|---|---|
| Captura de pantalla | HTTP 500, incluso con límite de 30 s | Funciona, 0,7 a 1,0 s |
| Lista de ventanas | ~10 s, sin entradas de texto | 4,4 s, con entradas de texto |
| Lectura de texto y botones de una ventana | No medido | Funciona, 5,2 a 5,4 s |

Resultados de la suite de tests del controlador de NOCA: 867 ejecutados, 866 superados, 1 omitido.

Simulación con 100 aplicaciones sanas y una solicitud de 10 segundos: todas las aplicaciones sanas se encontraron con hasta 14 aplicaciones colgadas; con 17 o más, algunas aplicaciones sanas podrían omitirse. Una aplicación lenta pero no colgada podría omitirse con tan solo 3 aplicaciones lentas.

## Requisitos de hardware

- No aplica VRAM: es un parche de software, no un modelo de inferencia.
- Requiere un Mac con Apple silicon para compilar y ejecutar el controlador.
- Herramientas necesarias: `git`, `uv` y Python 3.12.16.
- Permisos del sistema: Accessibility y Screen Recording.
- No hay binario precompilado; el ejecutable resultante es `dist/computer_controller`.
- Firma recomendada con certificado de Apple Development y el mismo identificador para conservar permisos entre reconstrucciones (`codesign --force --sign "<identity>" --identifier <your.identifier> dist/computer_controller`).
- No se dispone de datos de latencia o throughput más allá de las mediciones de la tabla anterior.

## Comparativa con modelos similares

No disponible. No hay modelos comparables en la información proporcionada; el artefacto es un parche de código sobre NVIDIA NOCA, no un modelo de IA. Como referencia de contexto, la alternativa sería usar NOCA v0.0.2 sin parche, que en las mismas condiciones devuelve HTTP 500 en las capturas y ~10 s sin texto en la lista de ventanas.

## Limitaciones y advertencias

- Las aplicaciones colgadas siguen ralentizando la lista de ventanas y la vista de texto, aunque ya no bloquean las capturas.
- En la simulación, con 17 o más aplicaciones colgadas (sobre 100 sanas y 10 s de solicitud) pueden omitirse aplicaciones sanas; con aplicaciones lentas pero no colgadas, la omisión puede ocurrir con tan solo 3.
- Cuando se omiten aplicaciones, NOCA escribe una advertencia en el log, pero la respuesta no lo indica: un agente podría operar con una visión incompleta del escritorio sin saberlo.
- No corrige el issue 159 de NVIDIA NOCA: la lectura de texto falla si una aplicación da el mismo identificador a dos ventanas (TextEdit lo hace).
- Es un parche no oficial, no respaldado por NVIDIA; los cambios podrían romperse en futuras versiones de NOCA.
- Requiere compilación manual y firma de código; sin firma con identificador estable, macOS puede perder los permisos de Accessibility y Screen Recording al reconstruir.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- No se dispone de información sobre sesgos, alucinación o rendimiento multilingüe porque el artefacto no es un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MrKingLollipop/noca-macos-stuck-apps
- Repositorio oficial de NVIDIA NOCA: https://github.com/NVIDIA/NOCA
- Issue 71 (aplicaciones colgadas en macOS): https://github.com/NVIDIA/NOCA/issues/71
- Issue 159 (identificadores de ventana duplicados): https://github.com/NVIDIA/NOCA/issues/159
- Perfil del colaborador hecisaza: https://github.com/hecisaza
- Perfil del colaborador blurxy: https://github.com/blurxy
- Documentación de uv: https://docs.astral.sh/uv/
