# AXERA-TECH/AXCL

## Resumen

AXCL no es un modelo de lenguaje, sino un paquete de software (driver y runtime) publicado por AXERA-TECH en Hugging Face bajo el identificador `AXERA-TECH/AXCL`. Proporciona los componentes necesarios para que los aceleradores de IA de la familia AX650 y AX8850 de AXERA funcionen como tarjetas PCIe externas conectadas a un host Linux o Windows, junto con un toolchain de compilacion cruzada para la plataforma AXHELIX (AX8860). El repositorio ocupa 2,9 GB y su licencia es BSD-3-Clause.

La version documentada en la model card es la v3.10.2, fechada el 21 de noviembre de 2025. Entre las novedades de esta entrega destacan el soporte de host con Windows 10 y Windows 11 (sin soporte de reboot), la actualizacion del SPL a traves de AXCL una vez arrancado el kernel, la devolucion del nombre real de chip segun el modelo instalado, la reduccion de solicitudes de interrupcion MSI por tarjeta a una sola, la capacidad de `axcl-smi` para resetear la subcard tras un panic del endpoint, y optimizaciones en la logica de heartbeat y en la velocidad de arranque.

Es relevante para desarrolladores que despliegan inferencia en hardware edge de AXERA y necesitan gestionar el ciclo de vida del acelerador desde el host: instalacion del driver, monitorizacion, recuperacion ante fallos y compilacion de kernels o aplicaciones para la plataforma. No contiene pesos de ningun modelo neuronal ni ofrece capacidades de generacion de texto, por lo que las secciones habituales de una ficha de modelo (parametros, contexto, benchmarks) no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete de driver y runtime para aceleradores AXERA AX650/AX8850; toolchain para AXHELIX AX8860) |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | no disponible (el repositorio contiene binarios de driver, paquetes de instalacion y toolchain precompilado) |

## Arquitectura y entrenamiento

No aplica: AXCL no es un modelo entrenado. Se trata de un conjunto de artefactos de software distribuidos en el repositorio. La model card describe dos areas: por un lado, `AXHELIX/toolchain/`, que contiene un toolchain precompilado de Clang para host Linux con sysroot multiarquitectura (la carpeta `3/` corresponde a la revision `3` de `manifest.lock`); por otro, en la raiz del repositorio, los paquetes de instalacion de driver y runtime para AX650 y AX8850, con nombres como `V3.16.0_*`, `v3.10.2`, `AXCL_*` y `pyAXCL`, que se mantienen en esa ubicacion por compatibilidad de enlaces.

La innovacion tecnica de la version v3.10.2 se centra en la gestion del acelerador como dispositivo PCIe: actualizacion del SPL desde el host tras el arranque del kernel, identificacion dinamica del modelo de chip, reduccion de interrupciones MSI a una por tarjeta, reset de la subcard desde `axcl-smi` ante un panic del endpoint, y mejoras de heartbeat y de tiempo de arranque. No hay datos de entrenamiento, dataset ni proceso de alineacion (RLHF/DPO) porque no existe un modelo de lenguaje asociado.

## Capacidades

- Instalacion y gestion de drivers y runtime para aceleradores AXERA AX650 y AX8850 en hosts Linux y Windows 10/11.
- Soporte de actualizacion del SPL a traves de AXCL una vez iniciado el kernel, en modo normal.
- Devolucion del nombre de chip segun el modelo real instalado.
- Monitorizacion y administracion mediante `axcl-smi`, incluida la capacidad de resetear la subcard tras un panic del endpoint.
- Toolchain de compilacion cruzada Clang para host Linux con sysroot multiarquitectura orientado a AXHELIX (AX8860).
- Enlaces Python mediante el paquete `pyAXCL`.
- No ofrece generacion de texto, razonamiento, codigo, vision, tool calling ni modo thinking: no es un modelo de IA generativa.

## Casos de uso

- Despliegue de inferencia en edge con aceleradores AXERA: instalar el driver y el runtime AXCL en el host para que la tarjeta AX650 o AX8850 ejecute cargas de vision o IA embebida, y gestionar su ciclo de vida con `axcl-smi`.
- Recuperacion automatica de aceleradores en produccion: usar la capacidad de reset de subcard tras un panic del endpoint para reducir el tiempo de inactividad sin reiniciar el host completo.
- Actualizacion de firmware en campo: aplicar actualizaciones del SPL a traves de AXCL desde el host una vez arrancado el kernel, simplificando el mantenimiento de flotas de dispositivos.
- Inventario y telemetria de hardware: aprovechar la devolucion del nombre de chip para identificar automaticamente el modelo instalado y adaptar la configuracion del software.
- Hosts Windows en entornos de desarrollo o laboratorio: desplegar la tarjeta en equipos con Windows 10/11 (sin reboot) para prototipado y pruebas, manteniendo Linux para produccion.
- Compilacion cruzada de aplicaciones para AXHELIX AX8860: utilizar el toolchain Clang con sysroot multiarquitectura para construir binarios destinados a la plataforma sin disponer de un host de esa arquitectura.
- Integracion con Python: emplear `pyAXCL` para orquestar el acelerador desde scripts de automatizacion o pipelines de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo neuronal, no procede comparar metricas de precision como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; AXCL es software de driver y runtime, no un modelo con pesos.
- GPU recomendadas: no aplica. El hardware destino son aceleradores AXERA AX650 y AX8850 conectados como tarjetas PCIe al host, y la plataforma AXHELIX (AX8860) para el toolchain.
- Compatibilidad con GPU de consumo: no aplica.
- Hosts soportados: Linux y, desde la v3.10.2, Windows 10 y Windows 11 (con la limitacion de que no se soporta reboot).
- Opciones de despliegue: paquetes de instalacion de driver y runtime del repositorio, `axcl-smi` para administracion y `pyAXCL` para integracion en Python. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. AXCL es un paquete de driver y runtime para aceleradores de hardware, no un modelo de lenguaje, por lo que no existe una categoria de modelos comparables en el sentido habitual. Como referencia de software de plataforma podria compararse con otros SDK de runtime para aceleradores edge, pero la informacion proporcionada no incluye alternativas concretas ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto ni ofrece ninguna capacidad cognitiva; cualquier expectativa en ese sentido es un error de interpretacion del repositorio.
- El soporte de Windows 10/11 en la v3.10.2 no incluye reboot; hay que consultar la guia oficial de configuracion en Windows antes de desplegar.
- La documentacion enlazada esta en chino (`axcl-docs.readthedocs.io/zh-cn/`), lo que puede dificultar la adopcion a equipos no sinohablantes.
- Los paquetes de la raiz se mantienen en su ubicacion por compatibilidad de enlaces; moverlos o renombrarlos puede romper instalaciones existentes.
- La licencia BSD-3-Clause permite uso comercial con obligacion de conservar el aviso de copyright y la clausula de no endorsement; conviene revisar los terminos de los componentes binarios de terceros incluidos.
- El numero de descargas (46) y de likes (4) es bajo, lo que sugiere una comunidad reducida y menos validacion externa.
- No se dispone de informacion sobre sesgos, alucinaciones ni limitaciones de contexto o idioma porque no aplica a este tipo de artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/AXCL
- Documentacion de AXCL: https://axcl-docs.readthedocs.io/zh-cn/
- Guia de configuracion en Windows: https://axcl-docs.readthedocs.io/zh-cn/latest/doc_guide_win_setup.html
- Toolchain AXHELIX: https://huggingface.co/AXERA-TECH/AXCL/tree/main/AXHELIX/toolchain
