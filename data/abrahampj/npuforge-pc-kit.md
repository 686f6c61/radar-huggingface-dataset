# AbrahamPJ/npuforge-pc-kit

## Resumen

`AbrahamPJ/npuforge-pc-kit` no es un modelo de lenguaje, sino un kit de herramientas para PC (x86_64 Linux) que convierte checkpoints single-file de Stable Diffusion 1.5 y SDXL en exportaciones para Nightmare Mobile, el formato de inferencia en NPU de Qualcomm (Snapdragon HTP) que consume la aplicación Android npuforge. El paquete, de 110.259.963 bytes comprimidos (607,8 MB descomprimidos, 128 ficheros más un manifiesto), permite compilar los grafos de inferencia sin necesidad de un teléfono físico, sustituyendo el compilador del dispositivo por el compilador x86_64 de QAIRT (Qualcomm AI Runtime 2.50.0.260828).

La versión 2, publicada en diciembre de 2026, añade checkpoints de 64 bits (F64), soporte para los objetivos `v73_4mb` (Snapdragon 8 Gen 3) y `v85` (8 Elite Gen 6), objetivos personalizados mediante `custom:` en la lista de `--target`, limpieza selectiva con `--work` y rechazo inmediato de checkpoints incompletos. El autor advierte que las pruebas de esta compilación se han pasado en un PC y que ninguna exportación generada con ella se ha cargado todavía en un teléfono.

Su relevancia actual es de nicho pero muy concreta: permite a desarrolladores de pipelines de difusión compilar y validar artefactos para NPU Snapdragon desde un entorno de integración continua Linux, sin depender de hardware móvil y con un árbol de licencias mixto que conviene auditar antes de un uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo de IA; es un kit de compilación y conversión de checkpoints (Stable Diffusion 1.5 y SDXL) a Nightmare Mobile para NPU Snapdragon HTP |
| Parámetros totales | No disponible (no aplica) |
| Parámetros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantización | No disponible de forma explícita; el kit admite checkpoints F64 además de los formatos previos |
| Idiomas soportados | No disponible |
| Licencia | Mixta (`other` / `mixed`): MIT para el código de npuforge, GPL-2.0 para QEMU, LGPL-2.1+ para glibc, GPL-3.0 con GCC Runtime Library Exception para libstdc++, Apache-2.0 con LLVM exception para libc++, licencia de Qualcomm para los ficheros QAIRT y procedencia no comercial (CC BY-NC 4.0, vía Local Dream) para las plantillas y las exportaciones resultantes |
| Formato de pesos | Entrada: checkpoints single-file de Stable Diffusion 1.5 y SDXL (`.safetensors` y similares); salida: exportaciones Nightmare Mobile (`.zip` por modelo y objetivo) |

## Arquitectura y entrenamiento

No hay un modelo entrenado detrás de este repositorio. El flujo técnico toma un checkpoint single-file y ejecuta dos escritores de pesos (`x86/componentconv`, para los codificadores de texto, y `x86/tplconv`, para los paquetes de pesos por grafo). A continuación, la biblioteca de plantillas aarch64 de la aplicación Android compone cada grafo bajo `qemu-aarch64` mediante `aload`, un cargador de bibliotecas Android en un proceso bionic estático, y `graphrec_record` graba ese grafo con sus pesos. Por último, `qnn-context-binary-generator` de QAIRT compila la grabación a través de `libgraphrec_replay_x86.so` para el `dsp_arch`, el `soc_model` y la VTCM del objetivo elegido, aplicando las opciones de grafo de la propia plantilla.

El paquete incluye sus propias bibliotecas glibc y de runtime C++, de modo que no instala nada a nivel de sistema y se ejecuta desde su propia carpeta. Requiere x86_64 Linux (funciona bajo WSL), Python 3.8 o superior, espacio en disco de aproximadamente tres veces el checkpoint y RAM suficiente para el compilador de QAIRT. El zip replica los nombres de fichero y los marcadores de la aplicación, y su `swap_features.json` declara a `npuforge-pc` como productor e incluye un bloque `target`.

## Capacidades

- Conversión de checkpoints single-file de Stable Diffusion 1.5 y SDXL a exportaciones Nightmare Mobile para objetivos Snapdragon HTP.
- Listado de objetivos disponibles con `npuforge-pc targets`, incluidos `v73_4mb` (8 Gen 3) y `v85` (8 Elite Gen 6) en esta versión.
- Objetivos personalizados mediante el prefijo `custom:` en el argumento `--target`.
- Inspección del resultado con `npuforge-pc inspect exports/model_v79.zip`.
- Escritura de checkpoints, plantillas y grafos con los mismos binarios y flags que la aplicación (`-O2 -ffp-contract=off`), lo que busca paridad entre la ruta de PC y la ruta móvil.
- Limpieza selectiva de ficheros temporales con `--work`, borrando solo lo generado por la propia ejecución.
- Rechazo inmediato de checkpoints incompletos.
- Descarga bajo demanda de las diferencias de inpainting de SD1.5 y SDXL (CreativeML OpenRAIL-M) y del VAE de SDXL (`madebyollin/sdxl-vae-fp16-fix`, MIT).
- Manifiesto `manifest.json` con tamaño, SHA-256 y versiones de cada fichero y paquete, más un directorio `licenses/` con todas las licencias y avisos de copyright.

## Casos de uso

- Integración continua de exportaciones móviles: un job en Linux x86_64 puede ejecutar `npuforge-pc convert model.safetensors --target v79 --out exports/` y archivar el `.zip` Nightmare Mobile como artefacto, sin depender de un teléfono conectado ni de un runner ARM.
- Precompilación en lote de familias de modelos: aplicar el mismo comando a un directorio de checkpoints de SD1.5 y SDXL para obtener exportaciones por objetivo (por ejemplo, `v73_4mb` y `v85`) y validarlas con `inspect` antes de distribuirlas a los dispositivos.
- Validación de la ruta de compilación QAIRT en un entorno de escritorio: al usar el compilador x86_64 y el emulador QEMU 8.2.2, el kit permite detectar errores de plantilla o de pesos antes de embarcar en teléfono.
- Reproducibilidad y auditoría de cadena de suministro: el `manifest.json` con tamaños y SHA-256 de 128 ficheros, junto con el directorio `licenses/`, facilita revisar qué entra en la build y bajo qué licencia.
- Investigación en inferencia NPU: comprobar cómo se compone un grafo de difusión para valores concretos de `dsp_arch`, `soc_model` y VTCM en un Snapdragon 8 Gen 3 antes de medir rendimiento real en hardware.
- Soporte a objetivos no publicados: con `custom:` en `--target`, experimentar con combinaciones de arquitectura y modelo de SoC que no vienen predefinidas en la lista, siempre que el compilador QAIRT las acepte.
- Reconstrucción de una exportación existente: reproducir en PC un modelo ya distribuido para la aplicación Android y comparar su manifiesto y marcadores con la versión original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato medido que aparece es que las pruebas del kit pasaron en un PC y que ninguna exportación generada con esta compilación se ha cargado todavía en un teléfono. La documentación remite a las cifras de memoria de QAIRT en `docs/PC.md`, no incluidas en el material facilitado.

## Requisitos de hardware

- CPU: x86_64 Linux (cualquier distribución, también bajo WSL). No hay soporte nativo para ARM ni para macOS en la información disponible.
- Python: 3.8 o superior.
- Disco: aproximadamente tres veces el tamaño del checkpoint, según la propia documentación.
- RAM: la necesaria para el compilador de QAIRT; el documento remite a las figuras medidas en `docs/PC.md`.
- GPU: no se especifica GPU dedicada; el kit incluye el compilador de QAIRT y el emulador QEMU 8.2.2 user-mode, por lo que la ruta descrita es de CPU.
- No hay indicación de que el kit quepa en una GPU de consumo ni de despliegue en GPU; no aplica.
- Despliegue: el artefacto generado es para NPU Snapdragon HTP (objetivos `v73_4mb`, `v85` y `custom:`), y no se documentan opciones de servidor como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; no se han proporcionado mediciones en hardware de destino.

## Comparativa con modelos similares

| Herramienta | Función | Objetivo | Licencia | Estado en esta ficha |
|---|---|---|---|---|
| npuforge PC kit 2 | Convierte checkpoints SD1.5 y SDXL a Nightmare Mobile en PC x86_64 Linux | NPU Snapdragon HTP | Mixta (MIT, GPL-2.0, LGPL-2.1+, licencia de Qualcomm y procedencia no comercial) | Datos descritos arriba |
| Aplicación npuforge Android | Misma conversión dentro del teléfono | NPU Snapdragon HTP | MIT para el código npuforge, con el resto de componentes según sus licencias | Mencionada como origen del flujo; no se detallan sus prestaciones |
| Exportador modificado de diffusers de Local Dream | Origen de las plantillas UNet | Exportación de difusión a NPU móvil | CC BY-NC 4.0 | Mencionado solo como procedencia de las plantillas |
| Otras herramientas de compilación NPU | No disponible | No disponible | No disponible | No hay datos suficientes en el material proporcionado |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene parámetros, contexto, idiomas ni benchmarks de razonamiento aplicables, por lo que no debe tratarse como tal en catálogos de modelos.
- Licencia mixta y no comercial: las plantillas UNet provienen del exportador modificado de diffusers de Local Dream (CC BY-NC 4.0), y el `npuforge-NOTICE` (sección 2) indica que las plantillas y, por tanto, las exportaciones generadas, arrastran procedencia no comercial. Verificar antes de cualquier uso comercial.
- Ficheros QAIRT: se redistribuyen por decisión del mantenedor y el proyecto no ha establecido permiso de Qualcomm (`licenses/npuforge-NOTICE`, sección 1). Es un riesgo legal abierto.
- Componentes GPL: QEMU está bajo GPL-2.0 y glibc bajo LGPL-2.1 o posterior; el kit publica las fuentes correspondientes de Ubuntu y ofrece facilitarlas durante al menos tres años, pero la redistribución combinada exige cumplimiento con esas licencias.
- Los checkpoints y LoRAs de entrada conservan sus propias licencias; las diferencias de inpainting descargadas bajo demanda son CreativeML OpenRAIL-M y el VAE de SDXL es MIT.
- Madurez: el propio autor avisa de que esta compilación solo se ha probado en PC y de que ninguna exportación hecha con ella se ha cargado en un teléfono. El objetivo `v85` compila pero no se ha ejecutado en dispositivo.
- Requisitos de recursos: espacio en disco de aproximadamente tres veces el checkpoint y RAM suficiente para el compilador de QAIRT; no hay cifras publicadas en el material disponible.
- Rendimiento sin caracterizar: no hay latencias, throughput ni número de tokens por segundo para los modelos exportados en NPU.
- Plataforma restringida: solo x86_64 Linux; no se documentan rutas para Windows nativo, macOS ni ARM.
- Faltan metadatos en Hugging Face: sin `pipeline` declarado, sin idiomas y sin descargas registradas; el objetivo del paquete debe deducirse del README y de la URL del repositorio.

## Enlaces

- [Repositorio en Hugging Face: AbrahamPJ/npuforge-pc-kit](https://huggingface.co/AbrahamPJ/npuforge-pc-kit)
- [Repositorio de npuforge en GitHub](https://github.com/AbrahamPaulJ/npuforge)
- [Repositorio de npuforge en GitHub (otra referencia)](https://github.com/AbrahamPaulJ/npuforge)
- [Fuentes de QEMU en Launchpad](https://launchpad.net/ubuntu/+source/qemu)
- [Fuentes de glibc en Launchpad](https://launchpad.net/ubuntu/+source/glibc)
