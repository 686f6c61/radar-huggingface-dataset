# AbrahamPJ/npuforge-oldchip-tools

## Resumen

`AbrahamPJ/npuforge-oldchip-tools` no es un modelo de IA, sino un repositorio de artefactos binarios publicado como paquete auxiliar del proyecto npuforge. Concretamente, contiene el archivo `npuforge-oldchip-1.zip` (56.065.815 bytes, SHA-256 `e22fa7ebbb405336dbfcd8c720de4f0159c237f5c9c96c3c9e29e4f80132600d`), que la aplicacion npuforge descarga cuando un telefono moderno compila una exportacion destinada a un chip Snapdragon mas antiguo.

El contenido del paquete son herramientas de compilacion para x86_64 que se ejecutan bajo box64 en el propio telefono: el compilador de contexto QAIRT de Qualcomm, la glibc de Ubuntu 2.39 parcheada por npuforge, librerias de runtime de Ubuntu 24.04 y el binario `libgraphrec_replay_x86.so`. No incluye pesos, tokenizador, configuracion de transformer ni codigo de inferencia.

Por tanto, este repositorio no debe evaluarse como un modelo de lenguaje: no genera texto, no tiene arquitectura de red neuronal y no se puede desplegar con vLLM, llama.cpp u Ollama. Su relevancia es de infraestructura: permite que la app npuforge compile grafos de modelos para aceleradores NPU de generaciones anteriores de Snapdragon desde un dispositivo Android moderno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un paquete de herramientas x86_64 para compilacion NPU) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | mixta (other / mixed): box64 0.4.3 MIT; glibc 2.39 LGPL-2.1+; librerias Ubuntu 24.04 LGPL, GPL-3.0 con GCC Runtime Library Exception, Apache-2.0 con LLVM exceptions; QAIRT 2.50.0.260828 bajo licencia de Qualcomm; `libgraphrec_replay_x86.so` MIT |
| Formato de pesos | no disponible (no hay pesos; el artefacto es un ZIP con binarios y librerias) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. El paquete contiene el compilador de contexto QAIRT 2.50.0.260828 de Qualcomm en version x86_64, emulado mediante box64 0.4.3 sobre Android, junto con la glibc 2.39 de Ubuntu 24.04 (`libc.so.6` y `ld-linux-aarch64.so.1` modificados por `tools/oldchip_glibc_patch.py`), librerias de runtime de Ubuntu 24.04 y el binario `libgraphrec_replay_x86.so` de npuforge. El paquete se genera con el script `tools/oldchip_bundle.sh` del repositorio npuforge.

La innovacion tecnica es de empaquetado y compatibilidad: permitir que un telefono con Snapdragon reciente ejecute un compilador x86_64 propietario mediante traduccion binaria (box64) y una glibc parcheada, para producir artefactos ejecutables en NPU de chips anteriores. El codigo fuente correspondiente a la glibc modificada se ofrece en `README.txt` conforme a LGPL.

## Capacidades

- No es un modelo generativo: no produce texto, codigo, imagenes ni audio.
- Compilacion de contexto QAIRT para aceleradores NPU de chips Snapdragon antiguos ("Build for" en la app npuforge).
- Ejecucion de binarios x86_64 sobre Android ARM64 mediante box64 0.4.3.
- Reproduccion de grafos mediante `libgraphrec_replay_x86.so`.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni modo de razonamiento.
- No dispone de vision, audio ni ninguna modalidad de inferencia.

## Casos de uso

- Compilacion de modelos para dispositivos antiguos: un desarrollador con un telefono Snapdragon reciente puede generar artefactos NPU para un chip de generacion anterior sin disponer de un PC x86_64, usando la app npuforge y este paquete.
- Integracion en el flujo de exportacion de npuforge: la app detecta la necesidad del bundle al seleccionar "Build for" con un chip antiguo, lo descarga y lo invoca de forma transparente.
- Reproduccion y depuracion de grafos NPU: `libgraphrec_replay_x86.so` permite reejecutar grafos capturados para diagnosticar problemas de compilacion en el dispositivo.
- Investigacion sobre traduccion binaria en Android: sirve como caso practico de ejecucion de toolchains x86_64 propietarias bajo box64 con glibc parcheada.
- Auditoria de licencias en pipelines moviles: el ZIP incluye `README.txt`, `manifest.json` y `licenses/`, lo que facilita la revision de cumplimiento en entornos corporativos.
- Distribucion de toolchains empaquetadas: el script `tools/oldchip_bundle.sh` sirve de referencia para construir bundles reproducibles con hash SHA-256 verificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere VRAM: no ejecuta inferencia de modelos.
- Se ejecuta en telefonos Android ARM64 compatibles con la app npuforge; el propio paquete emula binarios x86_64 con box64.
- No es aplicable el uso de A100, H100 o RTX 4090; el entorno objetivo es movil.
- Opciones de despliegue: descarga gestionada por la app npuforge desde el repositorio de Hugging Face; no procede vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del telefono y del grafo a compilar.
- Tamano del repositorio: 0,1 GB.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el artefacto no es un modelo de IA, sino un bundle de herramientas de compilacion especifico del ecosistema npuforge y QAIRT.

## Limitaciones y advertencias

- No es un modelo de lenguaje: cualquier evaluacion como modelo (MMLU, HumanEval, etc.) carece de sentido.
- Licencia mixta con componentes propietarios: QAIRT esta bajo la licencia de Qualcomm (`LICENSE.pdf`), lo que condiciona la redistribucion y el uso comercial.
- La glibc incluida esta modificada; el cumplimiento LGPL exige conservar la oferta escrita de codigo fuente en `README.txt`.
- Dependencia de box64 y de una glibc parcheada: posible fragilidad ante actualizaciones de Android o de los chips.
- Solo cubre chips Snapdragon antiguos dentro del flujo "Build for" de npuforge; no sirve para otros aceleradores.
- Sin garantias de soporte, mantenimiento ni actualizaciones por parte del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AbrahamPJ/npuforge-oldchip-tools
- Repositorio del proyecto npuforge: https://github.com/AbrahamPaulJ/npuforge
