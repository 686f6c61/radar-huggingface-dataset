# gtm-k/Qwen3-32B-magnitude-uniform3-fit10

## Resumen
Qwen3-32B-magnitude-uniform3-fit10 es un paquete experimental de cuantizacion mixta del modelo Qwen/Qwen3-32B, publicado por el autor gtm-k como artefacto del estudio "Protected Weights". No es un checkpoint estandar de Transformers ni un formato listo para inferencia: la receta de cuantizacion propia del estudio no supero uno de sus tres limites de calidad fijados de antemano (el cociente de perplejidad de WikiText-2 subio a 1,0736 frente al limite de 1,05). Se publica para permitir la verificacion del resultado.

El paquete almacena las matrices de atencion y feed-forward divididas en grupos de 128 pesos: los pesos con mayor valor absoluto se conservan como palabras BF16 exactas y el resto se codifica en siete niveles uniformes mas diez actualizaciones fijas de escala. Las embeddings, la cabeza de salida y las normalizaciones quedan sin tocar.

Su relevancia es metodologica y de investigacion reproducible, no de produccion: el mismo estudio muestra que presets estandar de HQQ cumplen los tres limites, y el propio autor advierte que el paquete solo ofrece una descarga mas pequena (34,6 GB frente a 65,5 GB), sin ganancias de velocidad ni de memoria en forma empaquetada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-32B; paquete de cuantizacion mixta) |
| Parametros totales | 32B (modelo base Qwen3-32B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Cuantizacion mixta propia: grupos de 128 pesos, k pesos de mayor magnitud en BF16 exacto y resto en 7 niveles uniformes (etiqueta "3-bit"); 8,0773 bits por peso en matrices objetivo y 8,4577 bits por parametro en el paquete completo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete propietario (`tensors/`, `manifest.json`, `diagnostics.json`) con decodificador Python (`hf32_decoder.py`); tras decodificar, safetensors BF16 densos |

## Arquitectura y entrenamiento
El modelo base Qwen3-32B es un transformer denso de 32.000 millones de parametros de la familia Qwen3. Este repositorio no entrena ni ajusta el modelo: aplica una receta de cuantizacion post-entrenamiento desarrollada en el proyecto Protected Weights. Cada fila de las matrices de atencion y cara anterior (feed-forward) se corta en grupos de 128 pesos; en cada grupo, los k pesos de mayor valor absoluto se conservan en BF16 exacto y el resto se mapea a siete niveles uniformes tras diez actualizaciones fijas de escala. El recuento k se deriva de una regla fija del estudio.

No se documentan detalles de los datos de entrenamiento de Qwen3-32B (tokens, composicion, RLHF/DPO) en la informacion proporcionada. Las innovaciones tecnicas del paquete son exclusivamente de compresion (proteccion de pesos de alta magnitud y cuantizacion uniforme de baja resolucion), y el autor declara explicitamente que no reclama novedad frente a metodos publicados como SpQR o SqueezeLLM, que no se ejecutaron en el estudio.

## Capacidades
- Capacidades heredadas del modelo base Qwen3-32B: generacion de texto, razonamiento, codigo y matematicas.
- Soporte de tool calling y function calling: no disponible como dato verificado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como dato verificado.
- Capacidades multilingues: no disponible (idiomas no declarados en el repositorio).
- Capacidad especial del paquete: decodificacion a BF16 denso con verificacion criptografica (hash del estado decodificado).
- El paquete no implementa inferencia directa en forma empaquetada; el autor no midio velocidad ni ahorro de memoria con los pesos empaquetados.

## Casos de uso
- Reproduccion de investigacion en cuantizacion: decodificar el paquete y verificar el hash del estado denso permite replicar los resultados del estudio Protected Weights con un protocolo fijado (perplejidad de WikiText-2 y ARC-Easy).
- Comparativa de metodos de cuantizacion: usar este artefacto junto a los presets HQQ 8-bit y 4-bit del mismo estudio para contrastar la receta propia con metodos estandar en un modelo de 32B.
- Auditoria de artefactos en el Hub: el `manifest.json` con hashes de los 716 archivos y del estado decodificado sirve para practicar o ejecutar verificacion de integridad de descargas.
- Docencia sobre precision mixta: ejemplo real de cuantizacion que incumple los propios limites de calidad establecidos, util para explicar el diseno de criterios de aceptacion.
- Estudio de sostenibilidad de almacenamiento: medir la reduccion del 47,15% en bytes de descarga (de 65,5 GB a 34,6 GB) sin beneficio en inferencia.
- Seleccion de linea base cuantizada: tras decodificar, el modelo denso puede evaluarse con las herramientas habituales para el modelo base, aunque la sobrecarga de descarga y decodificacion lo hace poco practico frente a alternativas estandar.

## Benchmarks y rendimiento

| Metrica | Original | Este paquete | Limite fijado | Cumple |
|---|---:|---:|---|---|
| Perplejidad WikiText-2 | 6,7149 | 7,2090 (cociente 1,0736) | Cociente <= 1,05 | No |
| ARC-Easy, aciertos de 2.376 | 1.978 | 1.969 (-0,38 puntos) | Cambio >= -2 puntos | Si |
| Tamano total, bytes | 65.540.210.599 | 34.636.678.646 (47,15% menor) | Menor que el original | Si |

El intervalo fijo del cambio en ARC-Easy va de -2,13 a +1,23 puntos. El autor indica que en el mismo estudio dos presets HQQ cumplieron los tres limites a este tamano: el de 8 bits (8,25 bits por peso objetivo, cociente de perplejidad 1,0010) y el de 4 bits (4,25 bits por peso objetivo, cociente 1,0435). No se publicaron resultados de inference speed ni de ahorro de memoria en forma empaquetada.

## Requisitos de hardware
- Descarga: aproximadamente 35 GB (canonico: 34,6 GB).
- Decodificacion: requiere un espacio adicional de unos 66 GB para los safetensors BF16 densos; el autor la ejecuto en una maquina en la nube con 16 vCPU y 124 GB de RAM en unos 14 minutos (hash felicita correctamente).
- Inferencia: una vez decodificado, los requisitos equivalen a los de Qwen3-32B en BF16 (aproximadamente 64 GB de pesos); el repositorio no proporciona cifras de VRAM medidas.
- GPU recomendadas: no disponible como dato publicado para este paquete; aplica la orientacion general del modelo base en BF16 (H100, A100 80 GB) o cuantizaciones adicionales posteriores para consumer.
- Cabe en consumer GPU: no en BF16 denso; no disponible para el formato empaquetado.
- Opciones de despliegue: decodificador propio (`hf32_decoder.py`, Python 3.11 y NumPy) para generar safetensors BF16; despues, servidores estandar de safetensors. No hay soporte de vLLM, llama.cpp, Ollama ni TGI para el formato empaquetado.
- Latencia y throughput: no disponibles (el estudio no los midio con pesos empaquetados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad frente a base | Bytes/param | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Este paquete (magnitude + uniform3 fit10) | 32B | No disponible | Perplejidad WikiText-2 x1,0736 (limite no cumplido) | 8,4577 | Apache 2.0 | Hub, descarga 34,6 GB |
| HQQ 8-bit sobre Qwen3-32B (mismo estudio) | 32B | No disponible | Perplejidad x1,0010 | 8,25 en pesos objetivo | Apache 2.0 (base) | Mencionado en el estudio |
| HQQ 4-bit sobre Qwen3-32B (mismo estudio) | 32B | No disponible | Perplejidad x1,0435 | 4,25 en pesos objetivo | Apache 2.0 (base) | Mencionado en el estudio |
| Qwen/Qwen3-32B original | 32B | No disponible | Referencia | 16 | Apache 2.0 | Hugging Face |

El paquete ocupa un almacenamiento casi identico al preset HQQ 8-bit (8,46 frente a 8,25 bits por parametro) con una perdida de perplejidad mucho mayor, y el preset HQQ 4-bit reduce a la mitad los bits con mejor cociente que este paquete.

## Limitaciones y advertencias
- El estudio marca el paquete como OUTSIDE: incumple el limite de calidad de perplejidad (1,0736 frente a 1,05) y su propia clase lo desaconseja.
- No es un checkpoint estandar de Transformers; la libreria declarada es `custom` y requiere un decodificador Python propio antes de usarlo.
- El paquete solo reduce la descarga; no hay evidencia de velocidad ni ahorro de memoria en forma empaquetada.
- La decodificacion exige mover manualmente `README.md` y `LICENSE` fuera del paquete (el manifiesto no los lista) y borrar la cache y `.gitattributes`; estos pasos fallan tal cual en PowerShell de Windows.
- Evidencia limitada: una sola familia (Qwen3), un solo evaluador fijado, conjuntos de prueba usados durante todo el estudio, y el selector se eligio tras los primeros resultados en 0,6B.
- No se ejecutaron metodos cercanos publicados (SpQR, SqueezeLLM); el autor no reclama novedad.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada.
- Uso comercial: la licencia del paquete y del base es Apache 2.0, pero el autor advierte que la calidad medida no lo hace recomendable para produccion.
- 0 descargas y 0 likes en el momento de la ficha; el repositorio se actualizo en la misma fecha de creacion.

## Enlaces
- Hugging Face: https://huggingface.co/gtm-k/Qwen3-32B-magnitude-uniform3-fit10
- Repositorio del estudio Protected Weights: https://github.com/gtm-k/protected-weights
- Paper del estudio: https://github.com/gtm-k/protected-weights/blob/main/paper/paper.md
- Imagen del scorecard citada en la model card: https://raw.githubusercontent.com/gtm-k/protected-weights/main/docs/img/scorecard.png
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Revision del base usada (`9216db5781bf21249d130ec9da846c4624c16137`): https://huggingface.co/Qwen/Qwen3-32B/tree/9216db5781bf21249d130ec9da846c4624c16137
