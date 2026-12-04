# AbrahamPJ/npuforge-pc-kit

## Resumen

`AbrahamPJ/npuforge-pc-kit` no es un modelo de IA en el sentido habitual, sino un kit de herramientas de conversion para PC. Se trata de un archivo comprimido (`npuforge-pc-kit-1.zip`, 109.115.236 bytes, 606,7 MB descomprimido, 124 archivos) que permite convertir checkpoints de Stable Diffusion 1.5 y SDXL en formato de archivo unico a exportaciones "Nightmare Mobile" para cualquier objetivo Snapdragon HTP desde un PC Linux x86_64, sin necesidad de un telefono. Lo desarrolla AbrahamPJ como parte del proyecto npuforge.

El kit reproduce el flujo de conversion de la aplicacion Android de npuforge, sustituyendo el compilador del telefono por el compilador x86_64 de QAIRT (Qualcomm AI Runtime) 2.50.0.260828. Incluye el ejecutable de linea de comandos `npuforge-pc`, los escritores de pesos `tplconv` y `componentconv` compilados para x86_64, lanzadores `sh`, ejecutables estaticos aarch64 para grabar grafos, un emulador QEMU 8.2.2 en modo usuario y las bibliotecas de QAIRT necesarias.

Es relevante porque permite a desarrolladores preparar modelos de difusion para aceleracion NPU en dispositivos Snapdragon sin disponer fisicamente del dispositivo, lo que facilita pipelines de CI/CD y pruebas automatizadas. No obstante, la ficha debe leerse con cautela: el repositorio no contiene pesos de modelo, sino binarios y utilidades, y las licencias son mixtas con implicaciones importantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (kit de herramientas de conversion; no es un modelo neuronal) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible (el kit compila grafos para HTP; no documenta cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Mixta: MIT (npuforge), GPL-2.0 (QEMU), LGPL-2.1+ (glibc), Apache-2.0 con excepcion LLVM (libc++), GPL-3.0 con excepcion de runtime GCC (libstdc++), licencia de Qualcomm (QAIRT), CC BY-NC 4.0 en la procedencia de plantillas |
| Formato de pesos | Entrada: checkpoints de archivo unico (`.safetensors`) de SD1.5 y SDXL; salida: exportaciones `.zip` para Nightmare Mobile |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, por lo que no hay arquitectura de red, datos de entrenamiento ni proceso de RLHF/DPO. El kit es una cadena de herramientas que, por cada checkpoint, ejecuta `componentconv` para escribir los codificadores de texto y `tplconv` para escribir un paquete de pesos por grafo con las recetas de la aplicacion. La biblioteca de plantillas aarch64 de la aplicacion compone cada grafo a partir de su paquete bajo `qemu-aarch64` (mediante `aload`, un cargador de bibliotecas Android en un proceso bionic estatico) y `graphrec_record` escribe ese grafo, pesos incluidos, en una grabacion.

Posteriormente, el `qnn-context-binary-generator` x86_64 de QAIRT compila la grabacion a traves de `libgraphrec_replay_x86.so` para el `dsp_arch`, `soc_model` y VTCM del objetivo elegido, con las opciones de grafo de la propia plantilla. El zip conserva los nombres y marcadores de archivo de la aplicacion, y su `swap_features.json` nombra a `npuforge-pc` como productor e incluye un bloque `target`. Los ejecutables x86_64 se compilaron con `-O2 -ffp-contract=off`, los mismos flags que la aplicacion.

## Capacidades

- Conversion de checkpoints de Stable Diffusion 1.5 y SDXL de archivo unico a exportaciones Nightmare Mobile.
- Seleccion de objetivo Snapdragon HTP mediante el parametro `--target` (por ejemplo, `v79`).
- Inspeccion de exportaciones generadas con el subcomando `inspect`.
- Listado de objetivos soportados con el subcomando `targets`.
- Ejecucion en cualquier distribucion Linux x86_64 (WSL incluido), sin instalacion en el sistema: el kit lleva su propia glibc y runtime de C++.
- Descarga bajo demanda de diferencias de inpainting de SD1.5 y SDXL (CreativeML OpenRAIL-M) y del VAE de SDXL (MIT).
- No incluye capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling: no es un modelo generativo.

## Casos de uso

- Preparacion de modelos para despliegue en movil: un equipo convierte un checkpoint SD1.5 o SDXL en un PC Linux y obtiene una exportacion lista para Nightmare Mobile en un Snapdragon concreto, sin necesidad de tener el telefono fisicamente.
- Integracion en CI/CD: el comando `npuforge-pc convert model.safetensors --target v79 --out exports/` puede ejecutarse en un runner Linux x86_64 para validar que un checkpoint se compila correctamente para el objetivo antes de publicarlo.
- Pruebas de compatibilidad multiobjetivo: usando `targets` e iterando sobre distintos `--target`, se verifica que un mismo checkpoint produce exportaciones validas para varias variantes de HTP.
- Auditoria de artefactos: `inspect exports/model_v79.zip` permite revisar el contenido y los metadatos de una exportacion antes de distribuirla.
- Desarrollo sin hardware: investigadores que trabajan en aceleracion NPU pueden grabar y compilar grafos en su estacion de trabajo usando el emulador QEMU incluido y las bibliotecas de QAIRT.
- Reproducibilidad de pipelines: al conservar nombres y marcadores de la aplicacion Android, el kit permite regenerar en PC exactamente las exportaciones que produciria el telefono, facilitando la depuracion.
- Formacion y prototipado: entornos docentes o de laboratorio pueden experimentar con el flujo de conversion de difusion a NPU sin invertir en dispositivos Snapdragon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad, latencia ni throughput de las exportaciones generadas.

## Requisitos de hardware

- CPU: x86_64; cualquier distribucion Linux (WSL funciona).
- Python 3.8 o superior.
- Disco: aproximadamente tres veces el tamano del checkpoint que se vaya a convertir.
- RAM: la necesaria para el compilador de QAIRT; la model card remite a las cifras medidas en `docs/PC.md`, que no se detallan en la informacion disponible.
- GPU: no se especifica ninguna GPU recomendada ni se indica que se requiera una; el kit no documenta VRAM estimada.
- No se indica si cabe en GPU de consumo; el proceso descrito es de compilacion en CPU.
- Opciones de despliegue del kit: ejecucion directa desde su carpeta, sin instalacion en el sistema.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada herramientas comparables de conversion de difusion a NPU Snapdragon desde PC; el propio proyecto npuforge (aplicacion Android) es el referente inmediato, pero no se aportan datos comparativos de rendimiento.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, imagenes ni codigo; es un kit de conversion. Cualquier expectativa de inferencia directa es incorrecta.
- Licencia mixta con riesgos legales: los archivos de QAIRT son de Qualcomm y se redistribuyen por decision del mantenedor, pero el proyecto no ha establecido permiso de Qualcomm (seccion 1 de `licenses/npuforge-NOTICE`).
- Procedencia no comercial: las plantillas UNet se derivaron mediante el exportador modificado de diffusers de Local Dream (CC BY-NC 4.0), por lo que las plantillas y, por tanto, las exportaciones que produce el kit tienen procedencia no comercial (seccion 2 de la NOTICE).
- Los checkpoints y LoRAs conservan sus propias licencias; el usuario debe verificarlas por separado.
- QEMU (GPL-2.0) y glibc (LGPL-2.1+) se distribuyen sin modificar; el mantenedor se compromete a facilitar las fuentes durante al menos tres anos desde la distribucion.
- Requiere un objetivo Snapdragon HTP valido; no se documentan en la informacion disponible los objetivos concretos soportados mas alla del ejemplo `v79`.
- Consumo de disco elevado (unas tres veces el checkpoint) y dependencia de la RAM del compilador de QAIRT.
- No se documentan sesgos, alucinaciones ni limitaciones de idioma porque no aplican a una herramienta de conversion.
- El repositorio no contiene pesos de modelo; las descargas y likes registrados son cero, lo que sugiere un proyecto muy reciente y con poca validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AbrahamPJ/npuforge-pc-kit
- Repositorio npuforge en GitHub: https://github.com/AbrahamPaulJ/npuforge
- Documentacion de conversion en PC: https://github.com/AbrahamPaulJ/npuforge (archivo `docs/PC.md`)
- Fuentes de QEMU en Ubuntu: https://launchpad.net/ubuntu/+source/qemu
- Fuentes de glibc en Ubuntu: https://launchpad.net/ubuntu/+source/glibc
