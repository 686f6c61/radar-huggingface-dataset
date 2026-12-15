# editrig/gpu-pack

## Resumen

`editrig/gpu-pack` no es un modelo de inteligencia artificial, sino un paquete de distribucion de software: una copia sin modificar del archivo `onnxruntime-linux-x64-gpu_cuda12-1.32.0.tgz` publicado por Microsoft en la release v1.32.0 de ONNX Runtime en GitHub. El repositorio lo mantiene el autor `editrig` (editrig.app) para que su aplicacion de efectos de IA descargue el runtime necesario para ejecutar inferencia con CUDA en Linux x64.

El contenido del repositorio ocupa aproximadamente 0,5 GB y consta de un unico archivo comprimido de 464.621.578 bytes con hash SHA-256 `78d4893569fb3a9ed61cb860a89241133c33e09b08d25043a1b6e72bd918099b`. No incluye pesos de red neuronal, tokenizador, configuracion de modelo ni ningun artefacto de inferencia: solo el binario y las bibliotecas de ONNX Runtime compiladas para CUDA 12.

Su relevancia es operativa mas que algorítmica: sirve como dependencia de despliegue para aplicaciones que ejecutan modelos ONNX en GPU NVIDIA bajo Linux, y su interes tecnico radica en la trazabilidad de la fuente (copia exacta verificable por hash de un asset oficial de Microsoft) y en la separacion explicita entre el runtime (MIT) y las bibliotecas de NVIDIA, que no se redistribuyen aqui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un runtime de inferencia ONNX) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (el runtime soporta modelos ONNX cuantizados, pero el repo no incluye ninguno) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT (ONNX Runtime, Microsoft); avisos de terceros en `licenses/ThirdPartyNotices.txt` |
| Formato de pesos | no disponible (el artefacto es un archivo `.tgz` con binarios y bibliotecas de ONNX Runtime) |
| Libreria declarada | onnxruntime |
| Plataforma | Linux x64, build CUDA 12 |
| Version de ONNX Runtime | 1.32.0 |
| Tamano del archivo | 464.621.578 bytes (aprox. 0,5 GB) |
| SHA-256 | `78d4893569fb3a9ed61cb860a89241133c33e09b08d25043a1b6e72bd918099b` |
| Tags | onnxruntime, cuda, editrig, license:mit, region:us |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene ningun modelo entrenado ni proceso de entrenamiento. El artefacto es el archivo `onnxruntime-linux-x64-gpu_cuda12-1.32.0.tgz`, una copia literal del asset publicado en la release v1.32.0 de ONNX Runtime en GitHub (`https://github.com/microsoft/onnxruntime/releases/tag/v1.32.0`). Segun la model card, nada del contenido fue compilado ni modificado por Editrig.

ONNX Runtime es un motor de ejecucion de grafos ONNX con backends de aceleracion por hardware; en esta variante el backend es CUDA 12 sobre Linux x64. El repositorio no incluye las bibliotecas de NVIDIA necesarias para ejecutar CUDA (runtime de CUDA, cuBLAS, cuRAND, cuDNN): la model card indica que la aplicacion las descarga directamente desde los servidores de NVIDIA (`https://developer.download.nvidia.com`) bajo los terminos de licencia de NVIDIA, y que nunca se replican en este repositorio.

## Capacidades

- Distribucion de ONNX Runtime 1.32.0 para Linux x64 con soporte CUDA 12, como dependencia de ejecucion para aplicaciones que corren modelos ONNX en GPU NVIDIA.
- Ejecucion de grafos ONNX en GPU mediante el backend CUDA del runtime (la capacidad concreta depende de los modelos ONNX que cargue la aplicacion consumidora, no de este repositorio).
- Verificacion de integridad mediante SHA-256 publicado en la model card.
- Trazabilidad de origen: el archivo es una copia sin cambios de un asset oficial de Microsoft.
- Separacion explicita de licencias: ONNX Runtime bajo MIT y avisos de terceros en `licenses/ThirdPartyNotices.txt`; software de NVIDIA no incluido.
- No incluye: generacion de texto, vision, tool calling, agentes, capacidades multilingues, modo de razonamiento ni ningun otro comportamiento de modelo de IA.

## Casos de uso

- Despliegue de aplicaciones de efectos de IA en Linux con GPU NVIDIA: el paquete proporciona el runtime ONNX con CUDA 12 que la aplicacion Editrig descarga para ejecutar sus efectos, evitando que el usuario final tenga que compilar ONNX Runtime desde fuente.
- Empaquetado reproducible de dependencias: el SHA-256 publicado permite fijar el artefacto en scripts de instalacion o en un gestor de paquetes interno y verificar que el binario descargado coincide con el asset oficial de Microsoft.
- Entornos con acceso restringido a GitHub: al estar alojado en Hugging Face, el archivo se puede obtener desde una infraestructura que solo permita el dominio de Hugging Face, manteniendo la misma procedencia.
- Base para pipelines de inferencia ONNX en produccion: una vez instalado el runtime, la aplicacion puede cargar modelos ONNX propios (por ejemplo, modelos de vision o de efectos graficos) y ejecutarlos en GPU mediante la API de ONNX Runtime.
- Auditoria de cadena de suministro: el repositorio documenta origen, licencia y hash de cada archivo, lo que facilita revisiones de cumplimiento en entornos corporativos.
- Referencia para separar runtime y drivers: sirve como ejemplo de distribucion en la que el runtime open source (MIT) se empaqueta por separado de las bibliotecas propietarias de NVIDIA, que el usuario descarga bajo la licencia del fabricante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de IA, no hay metricas de calidad (MMLU, HumanEval, GSM8K u otras) aplicables. Tampoco se publican en la model card cifras de latencia o throughput del runtime.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende por completo de los modelos ONNX que cargue la aplicacion que use el runtime; el paquete en si no ocupa VRAM.
- GPU recomendadas: no disponible en la model card. El build es para CUDA 12 sobre Linux x64, por lo que requiere una GPU NVIDIA compatible con CUDA 12 y los drivers correspondientes.
- Compatibilidad con GPU de consumo: no se especifica. Cualquier GPU NVIDIA con soporte de CUDA 12 deberia poder usar el runtime, pero el rendimiento y los requisitos de memoria vendran determinados por los modelos que se ejecuten.
- Opciones de despliegue: el artefacto es un `.tgz` con ONNX Runtime; se integra como biblioteca en aplicaciones nativas o en entornos Python que usen el paquete `onnxruntime-gpu` (aunque la model card solo documenta el archivo precompilado, no la via de instalacion). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este artefacto.
- Latencia y throughput estimados: no disponible.
- Dependencias externas: el runtime de CUDA, cuBLAS, cuRAND y cuDNN se descargan desde los servidores de NVIDIA; no estan incluidos en el repositorio.
- Sistema operativo y arquitectura: Linux x64 exclusivamente.

## Comparativa con modelos similares

No disponible: no existen modelos comparables porque el repositorio no contiene un modelo de IA. Como referencias del mismo tipo de artefacto (runtime ONNX), se podrian citar las releases oficiales de ONNX Runtime de Microsoft en GitHub (misma version 1.32.0, mismo archivo) y el paquete `onnxruntime-gpu` de PyPI, pero la informacion proporcionada no incluye datos de esos artefactos para construir una comparativa con cifras.

## Limitaciones y advertencias

- No es un modelo: no genera texto, no razona, no procesa imagenes ni lenguaje natural. Cualquier expectativa de uso como modelo de IA es incorrecta.
- Dependencia de NVIDIA: el paquete no incluye CUDA runtime, cuBLAS, cuRAND ni cuDNN; sin esos componentes descargados desde los servidores de NVIDIA y sin drivers compatibles con CUDA 12, el runtime no funciona.
- Plataforma unica: solo Linux x64 con CUDA 12. No hay build para Windows, macOS, ARM ni CPU en este repositorio.
- Sin datos de rendimiento: la model card no publica latencias, throughput ni requisitos de VRAM, por lo que no se puede dimensionar hardware a partir de esta informacion.
- Version fijada: corresponde a ONNX Runtime 1.32.0; no se documentan parches de seguridad posteriores ni actualizaciones en el repositorio.
- Licencias: el codigo de ONNX Runtime es MIT, pero las bibliotecas de NVIDIA que se descargan aparte se rigen por la licencia de NVIDIA, con las restricciones de redistribucion que esta imponga.
- Repositorio sin actividad ni comunidad: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas; no hay evidencia de mantenimiento continuado por parte del autor.
- Fecha de creacion y actualizacion: 15 de diciembre de 2026, con una ventana de actualizacion de unos cuatro minutos, lo que sugiere un repositorio de proposito unico para distribuir el archivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/editrig/gpu-pack
- Release oficial de ONNX Runtime v1.32.0: https://github.com/microsoft/onnxruntime/releases/tag/v1.32.0
- Archivo original en GitHub: https://github.com/microsoft/onnxruntime/releases/download/v1.32.0/onnxruntime-linux-x64-gpu_cuda12-1.32.0.tgz
- Servidor de descargas de NVIDIA (dependencias CUDA/cuDNN): https://developer.download.nvidia.com
- Aplicacion del autor: https://editrig.app
