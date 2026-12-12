# latentport/native-runtime

## Resumen

`latentport/native-runtime` no es un modelo de lenguaje. Se trata de un repositorio de binarios nativos precompilados para la biblioteca Python LatentPort, creada por Simon P. Villani. Estos binarios implementan operaciones nativas sobre el estado de inferencia, incluida la compactación, y se distribuyen como artefactos auxiliares que la librería descarga y fija a una revisión inmutable del repositorio.

El contenido del repositorio son archivos binarios (0,4 GB) para Windows x64 y Linux x64, compilados contra CUDA 13.0 y CUDA 12.8 respectivamente, y orientados exclusivamente a la arquitectura NVIDIA Blackwell SM120 con ABI nativa 2. No contiene pesos de ningún modelo, tokenizador ni configuración de transformer: cualquier evaluación de calidad de respuestas queda fuera de su alcance, tal y como aclara el propio autor.

Su relevancia es por tanto de infraestructura: permite a los usuarios de LatentPort 0.4.2 ejecutar operaciones de estado de inferencia en GPU Blackwell sin compilar desde fuente, con verificación criptográfica mediante recibos SHA-256. Para cualquiera que busque un modelo generativo, este repositorio no es el artefacto adecuado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje; binarios nativos de inferencia) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (los artefactos son binarios nativos, no pesos cuantizados) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache-2.0 para el codigo fuente de LatentPort; MIT para los componentes parcheados de llama.cpp/ggml |
| Formato de pesos | no disponible; los artefactos son binarios nativos y manifiestos JSON (`package-native.json`, `native-runtime.json`, `SHA256SUMS.txt`) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento asociado a este repositorio. Los artefactos son compilaciones nativas de la biblioteca LatentPort que implementan operaciones sobre el estado de inferencia, incluida la compactación del mismo. La matriz de compatibilidad publicada cubre Windows x64 con runtime CUDA 13.0 y Linux x64 con CUDA 12.8, ambas sobre NVIDIA Blackwell SM120 y ABI nativa 2.

El autor indica que los binarios son byte a byte idénticos a los fijados por LatentPort 0.4.2, y que los recibos SHA-256 verifican identidad de los artefactos, no la calidad de las respuestas de un modelo. Los archivos más antiguos conservan su propio `native-runtime.json`, `SHA256SUMS.txt` y un `native-build.json` embebido, mientras que los archivos nuevos del paquete no incluyen ese recibo de compilación embebido. Las instrucciones de compilación están en el directorio `native` del repositorio de GitHub.

## Capacidades

- Distribución de binarios nativos para las operaciones de estado de inferencia de LatentPort, incluida la compactación.
- Instalación mediante `pip install --upgrade latentport` seguida de `latentport install-native`.
- Fijación de la descarga nativa a una revisión inmutable del repositorio.
- Verificación de integridad mediante SHA-256 y recibos de identidad por plataforma.
- Soporte limitado a Windows x64 y Linux x64 sobre GPU NVIDIA Blackwell SM120 con ABI 2.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.
- No incluye modelos base ni pesos de puente: el autor indica que se distribuyen por separado, junto con los controladores de NVIDIA.

## Casos de uso

- Despliegue de LatentPort en servidores Linux con GPU Blackwell: instalar el paquete y ejecutar `latentport install-native` para obtener los binarios CUDA 12.8 sin compilar desde fuente.
- Estaciones de trabajo Windows con GPU Blackwell: usar los binarios CUDA 13.0 para las operaciones nativas de estado de inferencia, incluida la compactación.
- Integración en CI/CD: fijar la revisión del repositorio y validar los SHA-256 de `package-native.json` como paso de verificación de integridad antes de desplegar.
- Auditoría de cadena de suministro: comparar los recibos SHA-256 con los artefactos esperados por la versión de LatentPort instalada.
- Reconstrucción desde fuente: usar las instrucciones del directorio `native` para generar binarios en plataformas no cubiertas (otras arquitecturas GPU o versiones de CUDA).
- Conservación de clientes antiguos: mantener los archivos de `native-runtime.json` para clientes fijados a versiones anteriores de la librería.
- Desarrollo de tooling sobre el estado de inferencia: aprovechar las operaciones nativas de compactación en pipelines propios que ya dependan de LatentPort.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor señala explícitamente que los recibos SHA-256 verifican identidad de los artefactos, no la calidad de las respuestas de un modelo.

## Requisitos de hardware

- GPU NVIDIA con arquitectura Blackwell SM120; otras arquitecturas requieren una compilación compatible y validación propia.
- Windows x64 con runtime CUDA 13.0 o Linux x64 con runtime CUDA 12.8.
- ABI nativa 2; es necesario comprobar `native-runtime.json` y la guía de instalación frente a la versión del paquete, la GPU y el runtime CUDA.
- Los controladores de NVIDIA se distribuyen por separado.
- VRAM estimada: no disponible (el repositorio no contiene pesos de modelo).
- GPU recomendadas: no disponible; la única restricción documentada es Blackwell SM120.
- Despliegue: instalación vía pip y el comando `latentport install-native`; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo de lenguaje, por lo que no existe una comparación significativa con modelos generativos en parámetros, contexto o rendimiento. Su equivalente funcional sería el conjunto de binarios nativos de otras librerías de inferencia, para los que no se proporciona información comparativa.

## Limitaciones y advertencias

- No es un modelo: no genera texto ni ofrece ninguna capacidad cognitiva; usarlo como sustituto de un modelo es un error de categoría.
- Soporte restringido a Windows x64 y Linux x64 sobre NVIDIA Blackwell SM120 con ABI 2; otras configuraciones exigen compilación y validación propias.
- Los modelos base, los pesos de puente y los controladores de NVIDIA se distribuyen por separado y no están incluidos.
- Los archivos nuevos del paquete no incluyen el recibo de compilación embebido `native-build.json` que sí conservan los archivos antiguos.
- La licencia Apache-2.0 cubre el código fuente de LatentPort; los componentes parcheados de llama.cpp/ggml mantienen licencia MIT y sus avisos deben conservarse al redistribuir binarios.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, sin pipeline ni idiomas declarados, lo que limita la evidencia de uso en producción.
- No se dispone de información sobre sesgos, alucinación o límites de contexto porque no aplica a un artefacto binario de infraestructura.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/latentport/native-runtime
- GitHub de LatentPort: https://github.com/LatentPort/latentport
- Paquete en PyPI: https://pypi.org/project/latentport/
- Guía de instalación: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- Documentación de la API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Fuente e instrucciones de compilación nativa: https://github.com/LatentPort/latentport/tree/main/native
- Perfil del autor: https://au.linkedin.com/in/simon-villani
