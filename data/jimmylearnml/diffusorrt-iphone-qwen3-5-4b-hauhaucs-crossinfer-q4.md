# jimmylearnML/DiffusorRT-iPhone-Qwen3.5-4B-HauhauCS-CrossInfer-Q4

## Resumen

DiffusorRT-iPhone-Qwen3.5-4B-HauhauCS-CrossInfer-Q4 es un paquete de pesos cuantizados en formato DiffusorRT Q4 (grupo 64) derivado del modelo Qwen3.5-4B en su variante sin censura HauhauCS-Aggressive, publicado por el usuario jimmylearnML. No se trata de un modelo entrenado desde cero, sino de una conversion: el autor toma el checkpoint BF16 en GGUF del repositorio HauhauCS y lo convierte al formato propietario DiffusorRT para su ejecucion en dispositivos iPhone mediante Core ML. El paquete se completa con el componente DFlash de z-lab, compilado tambien para Core ML con la cabeza de salida correspondiente, y ambos deben instalarse de forma conjunta.

El modelo resuelve un problema muy concreto: llevar un LLM de aproximadamente 4.000 millones de parametros a inferencia local en iOS 18 o superior dentro de la aplicacion Diffusor, que no es un runtime generico sino un entorno de ejecucion especifico. La relevancia es por tanto acotada: se trata de un artefacto de despliegue para una app concreta, no de un modelo de proposito general para servidores o pipelines en la nube.

La informacion disponible es escasa. La model card no detalla arquitectura interna, composicion del dataset de entrenamiento, numero de tokens ni resultados de benchmarks. El repositorio ocupa 3,0 GB y no registra descargas ni interacciones en el momento de la consulta. La licencia se declara dual Apache-2.0 y MIT, y el paquete incluye ficheros LICENSE y LICENSE-DFlash, ademas de un iphone-pack.json con hashes SHA-256 para verificar la integridad de los componentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen3.5-4B; detalles no publicados en la model card) |
| Parametros totales | aproximadamente 4.000 millones (inferido del nombre del modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | DiffusorRT Q4, grupo 64 (unica variante publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 y MIT (dual; ver LICENSE y LICENSE-DFlash en el repo) |
| Formato de pesos | DiffusorRT Q4 para Core ML (convertido desde BF16 GGUF); componente DFlash compilado para Core ML |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Por el identificador Qwen3.5-4B se infiere que procede de la familia Qwen 3.5 de 4.000 millones de parametros, pero no se confirma si emplea transformer denso, atencion lineal u otra variante. El autor no aporta informacion sobre capas, dimensiones ocultas, cabezas de atencion ni vocabulario.

Respecto al entrenamiento, no hay datos. El modelo base HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive es un fine-tune orientado a eliminar restricciones de contenido, pero la model card de esta conversion no documenta el dataset, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO. El segundo componente, z-lab/Qwen3.5-4B-DFlash, se integra como cabeza de salida compilada para Core ML; la model card no explica su funcion tecnica exacta (posiblemente decodificacion especulativa o un cabezal auxiliar), por lo que no se puede confirmar su papel.

La innovacion tecnica del paquete es el pipeline de conversion: BF16 GGUF a DiffusorRT Q4 con agrupacion de 64, mas la compilacion de DFlash a Core ML. Esto permite ejecutar el modelo en hardware Apple movil, algo que los formatos estandar (GGUF, safetensors) no cubren directamente en iOS sin un runtime adicional.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3.5-4B.
- Contenido sin filtro: la variante HauhauCS-Aggressive elimina las restricciones de seguridad del modelo original, lo que incluye la generacion de material no censurado.
- Razonamiento y codigo: capacidades esperables de un modelo de 4B de la familia Qwen, aunque no se documentan explicitamente en la model card.
- Soporte multilingue: no disponible; no se especifican idiomas.
- Tool calling y function calling: no disponible; no se menciona en la documentacion.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Vision: el autor indica explicitamente que no se incluye torre de vision ("No photo tower").
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en iPhone dentro de la app Diffusor: el paquete esta disenado para instalarse en una build compatible de Diffusor sobre iOS 18 o superior, con los dos componentes (modelo Q4 y DFlash) instalados conjuntamente.
- Generacion de texto sin conexion en dispositivos Apple: al ejecutarse via Core ML, permite respuestas locales sin enviar datos a un servidor, util para escenarios de privacidad.
- Prototipado de experiencias conversacionales sin censura en movil: la variante HauhauCS-Aggressive esta pensada para desarrolladores que necesitan un modelo sin filtros de contenido en pruebas controladas.
- Evaluacion de pipelines de cuantizacion DiffusorRT: sirve como referencia para medir la perdida de calidad de BF16 GGUF a Q4 grupo 64 en hardware Apple.
- Pruebas de integracion de cabezas DFlash en Core ML: el paquete permite validar el emparejamiento entre el modelo principal y la cabeza compilada de z-lab.
- Verificacion de integridad en despliegues: el fichero iphone-pack.json con hashes SHA-256 facilita la validacion de los artefactos en pipelines de distribucion a dispositivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el destino es hardware Apple movil con memoria unificada. El repo ocupa 3,0 GB, lo que da una idea del espacio en disco necesario.
- GPU recomendadas: no disponible; el modelo esta compilado para Core ML y se ejecuta en el hardware Apple del iPhone compatible con iOS 18 o superior.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el formato DiffusorRT Q4 no es un formato estandar para CUDA.
- Opciones de despliegue: exclusivamente la app Diffusor en iOS 18 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato propietario probablemente no es compatible con ellos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffusorRT-iPhone-Qwen3.5-4B-HauhauCS-CrossInfer-Q4 | aprox. 4B | no disponible | DiffusorRT Q4 / Core ML | Apache-2.0 + MIT | iOS 18+ via Diffusor |
| HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive (base) | aprox. 4B | no disponible | BF16 GGUF | no disponible en esta ficha | Hugging Face |
| z-lab/Qwen3.5-4B-DFlash (componente) | aprox. 4B | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

La comparativa con alternativas de la misma categoria (LLMs de 4B para movil) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido sin filtro: el modelo base es una variante sin censura que, segun el propio autor, puede producir contenido no filtrado o inexacto. No es adecuado para produccion orientada al publico general sin moderacion adicional.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fidelidad; un modelo de 4B sin benchmarks publicados presenta riesgo elevado de fabricar datos.
- Dependencia de la app Diffusor: el formato DiffusorRT Q4 es propietario y solo funciona en builds compatibles de Diffusor sobre iOS 18 o superior; no es portable a otros runtimes.
- Instalacion acoplada: el modelo Q4 y el componente DFlash deben instalarse juntos; una instalacion parcial puede fallar.
- Idiomas y contexto no documentados: no se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar comportamiento multilingue o conversaciones largas.
- Licencia dual: se declaran Apache-2.0 y MIT, pero el uso comercial debe verificarse contra los ficheros LICENSE y LICENSE-DFlash incluidos, ya que el modelo base puede tener terminos adicionales no reflejados en esta ficha.
- Ausencia de vision: no se incluye torre de vision, por lo que no admite entradas de imagen.
- Sin traccion verificable: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jimmylearnML/DiffusorRT-iPhone-Qwen3.5-4B-HauhauCS-CrossInfer-Q4
- Modelo base (variante sin censura): https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive/tree/c09cdbcdb1fefad6d335809d445621b5f5ba0c6e
- Componente DFlash: https://huggingface.co/z-lab/Qwen3.5-4B-DFlash/tree/96899cc270945f554998309580b08a04a05a3187
