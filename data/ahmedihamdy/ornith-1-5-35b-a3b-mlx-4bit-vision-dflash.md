# ahmedihamdy/Ornith-1.5-35B-A3B-MLX-4bit-vision-DFLASH

## Resumen

Ornith-1.5-35B-A3B-MLX-4bit-vision-DFLASH es un paquete comunitario distribuido por el usuario ahmedihamdy que reempaqueta el modelo Ornith 1.5 35B-A3B del equipo Ornith en formato MLX de 4 bits para Apple Silicon, le reincorpora su torre de visión original y le anade el modelo borrador DFlash del propio equipo Ornith para decodificacion especulativa. No es un lanzamiento oficial de Ornith: es una integracion pensada para funcionar con la aplicacion Astronomical, un cliente de escritorio gratuito y de codigo abierto para ejecutar modelos en local en Mac.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 35.107.180.016 parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun la convencion de nomenclatura A3B. La arquitectura declarada en los tags es qwen3_5_moe, lo que indica que Ornith 1.5 deriva de la familia Qwen 3.5 MoE. La torre de vision anade 447 millones de parametros en bf16 (27 bloques) y el borrador DFlash consta de 6 capas que leen 8 de las 40 capas del modelo principal.

La relevancia de este paquete es practica: permite ejecutar un modelo multimodal de 35B en un Mac de 32 GB de memoria unificada, algo inviable en bf16, combinando cuantizacion de 4 bits en los expertos con routers de 8 bits, y acelerando la decodificacion mediante especulacion con arbol de borradores. Su licencia MIT facilita el uso comercial, aunque la model card solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen3_5_moe), 40 capas; torre de vision de 27 bloques |
| Parametros totales | 35.107.180.016 (texto) + 447 M (vision, bf16) |
| Parametros activos | Aproximadamente 3.000 M (convencion A3B; no se detalla el reparto exacto) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits afines en expertos, routers de 8 bits, group size 64; torre de vision en bf16 |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), mas configuracion de preprocesado y video |

## Arquitectura y entrenamiento

El modelo principal es un transformer de mezcla de expertos con 40 capas y 35.107 millones de parametros totales, de los que se activan unos 3.000 millones por token. En este paquete los pesos de texto se mantienen sin modificar respecto a ornith-ai/Ornith-1.5-35B-A3B-MLX-4bit: cuantizacion afín de 4 bits para los expertos, routers a 8 bits y tamano de grupo 64. La torre de vision, de 27 bloques y 447 millones de parametros en bf16, se toma del checkpoint original en bf16 y se verifica contra los pesos de texto comparando 24 tensores que ambas fuentes mantienen sin cuantizar; los 24 coinciden, lo que confirma la correspondencia entre torre y pesos.

La innovacion destacable es el borrador DFlash (credito a z-lab), un modelo de 6 capas (5 de ventana deslizante y 1 de atencion completa) que lee las activaciones de 8 de las 40 capas del modelo principal y propone varios tokens candidatos. El modelo principal verifica todos los candidatos en un solo paso y conserva unicamente los que habria generado el mismo, de modo que la salida final es identica a la decodificacion sin borrador; el borrador solo determina cuantos tokens se aceptan por paso. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y generacion de codigo: la model card ilustra su uso con una peticion de funcion Python para fusionar dos listas ordenadas.
- Vision e image-text-to-text: descripcion de imagenes y lectura de texto presente en ellas; se verifico que transcribio exactamente las tres lineas de texto de una imagen real.
- Entrada de video: el paquete incluye video_preprocessor_config.json, lo que sugiere soporte de entrada de video en el pipeline multimodal.
- Decodificacion especulativa con arbol de borradores DFlash, con mayor beneficio en texto predecible como el codigo.
- Capacidades de tool calling, function calling y razonamiento multi-paso en agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de vision en local: responder preguntas sobre imagenes (capturas, fotos, documentos escaneados) sin que los datos salgan del Mac, gracias a la torre de vision integrada y al pipeline image-text-to-text.
- Extraccion de texto de imagenes: transcribir capturas o fotografias de documentos; la model card documenta una transcripcion exacta de tres lineas de texto en una imagen real.
- Generacion de codigo en el editor: el modelo escribe funciones y fragmentos de codigo en ingles, y la decodificacion especulativa acelera especialmente este tipo de texto predecible.
- Prototipado de agentes en local: usar el modelo como motor de un asistente de escritorio con Astronomical, con la ventaja de que nada de lo tecleado o mostrado abandona la maquina.
- Analisis de imagenes en flujos privados: revision de material sensible (medico, legal, interno) donde la confidencialidad impide enviar datos a APIs en la nube.
- Desarrollo y evaluacion de tecnicas de decodificacion especulativa: el paquete incluye el borrador DFlash y su configuracion, lo que permite estudiar el impacto del arbol de borradores en la tasa de aceptacion y el throughput.
- Educacion e investigacion sin GPU dedicada: ejecutar un MoE de 35B multimodal en un portatil Apple Silicon de 32 GB para experimentos docentes o pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta datos operativos: unos 19,7 GB de disco, unos 19,1 GB de memoria de modelo (cabe en el limite por defecto de un Mac de 32 GB) y decodificacion acelerada solo en Macs de la familia M5, cuyas unidades matriciales de GPU usan los kernels del borrador; en Macs sin GPU M5 el modelo funciona pero decodifica un token por paso.

## Requisitos de hardware

- Disco: aproximadamente 19,7 GB para el paquete completo (repo de 21,2 GB).
- Memoria: aproximadamente 19,1 GB de memoria de modelo; encaja en el limite por defecto de un Mac de 32 GB.
- Aceleracion: la decodificacion especulativa requiere una GPU de la familia M5; en otros chips Apple Silicon el modelo se ejecuta sin borrador, a un token por paso.
- Sistema: macOS 14 o posterior sobre Apple Silicon.
- Despliegue: aplicacion Astronomical (gratuita y de codigo abierto) en version posterior a 0.2.123; la libreria subyacente es MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con este formato de pesos MLX.
- Latencia y throughput: no disponibles; solo se indica cualitativamente que el borrador acelera la decodificacion, con mayor efecto en texto predecible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-4bit-vision-DFLASH | 35,1 B totales / ~3 B activos | No disponible | Si (447 M, bf16) | MIT | Hugging Face, formato MLX |
| ornith-ai/Ornith-1.5-35B-A3B (base bf16) | 35,1 B totales / ~3 B activos | No disponible | Si (torre original) | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-35B-A3B-MLX-4bit | 35,1 B totales / ~3 B activos | No disponible | No (solo texto) | MIT | Hugging Face, formato MLX |
| ornith-ai/Ornith-1.5-35B-A3B-DFlash | Borrador de 6 capas | No aplica | No | MIT | Hugging Face |

Frente al checkpoint bf16, este paquete reduce el peso en disco y memoria a costa de una perdida de precision en los expertos (4 bits) y mantiene la torre de vision en bf16. Frente al MLX-4bit de texto, anade vision y el borrador DFlash. No se dispone de datos de rendimiento comparado con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Es un paquete comunitario, no una version oficial de Ornith; la integracion de vision y borrador la ha realizado ahmedihamdy y su validez depende de esa verificacion.
- Solo declara soporte de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- La cuantizacion a 4 bits de los expertos puede degradar tareas sensibles a la precision numerica (matematicas, codigo complejo) respecto al modelo bf16.
- La decodificacion especulativa solo acelera en GPUs M5; en el resto de Macs el rendimiento sera notablemente inferior.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- Riesgo de alucinacion y sesgos: inherente a los modelos generativos; no se aporta informacion especifica sobre sesgos conocidos del modelo base.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificacion previa.
- Uso comercial permitido por la licencia MIT, pero conviene revisar el archivo NOTICE para confirmar la procedencia y las condiciones de cada componente (torre de vision y borrador DFlash).
- La inferencia esta ligada al ecosistema MLX y a Astronomical; no es portable a stacks CUDA sin conversion de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-MLX-4bit-vision-DFLASH
- Modelo base de texto MLX 4-bit: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-MLX-4bit
- Modelo base bf16 con vision: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Modelo borrador DFlash: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-DFlash
- Aplicacion Astronomical: https://getastronomical.com/
- Descargas de Astronomical: https://github.com/aosama/astronomical/releases/latest
