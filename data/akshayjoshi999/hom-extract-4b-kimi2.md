# akshayjoshi999/hom-extract-4b-kimi2

## Resumen

hom-extract-4b-kimi2 es un modelo de extraccion estructurada de informacion (structured extraction) desarrollado por el usuario akshayjoshi999 y publicado en Hugging Face. Se trata de un ajuste fino mediante LoRA (rango 16, alpha 32) sobre el modelo base Qwen3.5-4B de Alibaba, con los pesos del adaptador fusionados en los pesos base. El modelo esta disenado especificamente para generar JSON valido a partir de texto, imagen y audio, siguiendo un esquema JSON proporcionado en el prompt y empleando decodificacion restringida por esquema.

El modelo cuenta con 4.659.865.088 parametros totales (aproximadamente 4,66 mil millones) y un tamano de repositorio de 9,3 GB. La arquitectura subyacente es la de Qwen3.5-4B, un transformer multimodal con capacidad de entrada image-text-to-text, e incluye los 15 tensores `mtp.*` de prediccion multi-token del modelo base, lo que permite emplear decodificacion especulativa MTP-3.

Su relevancia radica en que aborda una tarea muy concreta y de alto valor en produccion: la conversion de documentos heterogeneos (texto, imagenes, audio) en JSON estructurado conforme a un esquema. El autor lo describe explicitamente como un candidato de investigacion, privado hasta que el propietario lo libere, y proporciona resultados comparativos frente al modelo base con intervalos de confianza bootstrap, lo que aporta rigor metodologico poco habitual en ajustes finos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B), con tensores de prediccion multi-token (MTP) |
| Parametros totales | 4.659.865.088 (aprox. 4,66 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 mencionado como opcion de servicio; no se detallan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`, Apache-2.0), un transformer multimodal capaz de procesar entradas de texto e imagen (pipeline image-text-to-text). Sobre el se aplico un ajuste fino con LoRA de rango 16 y alpha 32, tasa de aprendizaje 3e-5, durante una epoca (57 actualizaciones sobre 16 registros cada una), tras lo cual el adaptador se fusiono en los pesos base. Se conservan los 15 tensores `mtp.*` del modelo base, lo que habilita la decodificacion especulativa MTP-3. La plantilla de chat esta parcheada para que el modo de razonamiento (etiquetas think) este desactivado por defecto y deba activarse explicitamente.

El conjunto de datos de entrenamiento consta de 909 registros de flujo, con 609 registros sinteticos distintos mas 100 ejemplos repetidos tres veces. De los registros sinteticos, 562 fueron generados por Kimi-K3.1-Pro (Moonshot AI, via Nebius Token Factory) y 47 por Kimi-K3 (Moonshot AI, via Baseten). Cada registro se conservo solo cuando una comprobacion de consenso exacto contra un segundo modelo (GLM-5.4 de Z.ai, usado unicamente como verificador) y las comprobaciones de fundamentacion coincidieron. Los 100 ejemplos del conjunto de practica proporcionado por el organizador (split de entrenamiento) se repitieron tres veces; el holdout de 30 ejemplos no esta en entrenamiento (solapamiento de identificadores cero). No se usaron datos de entrenamiento del benchmark SOB ni salidas de modelos de Anthropic o Google. Los objetivos se renderizan imitando la salida del propio modelo base: JSON con indentacion de dos espacios, Unicode, orden de claves del esquema y numeros enteros como enteros (no `12.0`).

## Capacidades

- Extraccion estructurada de informacion a JSON conforme a un esquema proporcionado en el prompt, con decodificacion restringida por esquema (`json_schema`).
- Procesamiento multimodal de entrada: texto, imagen y audio (segun los resultados reportados por modalidad).
- Generacion de JSON con formato consistente: indentacion de dos espacios, Unicode, orden de claves y enteros sin parte decimal.
- Abstencion con valor nulo (null-abstention) para hojas del esquema sin informacion disponible en la entrada.
- Razonamiento opcional mediante etiquetas think, desactivado por defecto y activable de forma explicita.
- Decodificacion especulativa MTP-3 gracias a la conservacion de los tensores de prediccion multi-token.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).

## Casos de uso

- Extraccion de campos de facturas y albaranes: a partir de la imagen del documento y un esquema JSON con campos como numero de factura, fecha, base imponible e IVA, el modelo genera el JSON estructurado con decodificacion restringida, garantizando parseo valido (tasa de parseo de 1,0 reportada en todos los conjuntos de evaluacion).
- Digitalizacion de formularios escaneados: el modelo recibe la imagen del formulario y el esquema de campos, y devuelve los valores extraidos con tipos correctos (enteros como enteros, no como flotantes), lo que simplifica la carga directa en bases de datos.
- Transcripcion estructurada de audio: a partir de una entrada de audio y un esquema, extrae datos como nombres, fechas o importes mencionados en la grabacion; el autor reporta mejora en la modalidad de audio en el holdout de practica (de 26,16 a 31,58 puntos de coincidencia exacta).
- Procesamiento de correos y documentos de texto libre: dado un correo con un esquema de pedido, extrae lineas de articulos, cantidades y direcciones de envio, con capacidad de abstencion nula cuando un campo no aparece.
- Enriquecimiento de datos en pipelines ETL: integrado en un pipeline que alimenta documentos heterogeneos y un esquema comun, el modelo normaliza la salida a JSON con orden de claves fijo, lo que facilita el consumo aguas abajo sin postprocesado.
- Verificacion y validacion documental: con la capacidad de abstencion nula, el modelo puede marcar campos ausentes como null en lugar de inventar valores, util en procesos de auditoria donde un dato inventado es costoso.
- Prototipado de agentes de extraccion: al soportar decodificacion restringida por esquema y mantener la plantilla de chat con razonamiento desactivable, puede integrarse en flujos donde se alterna extraccion rapida y razonamiento explicito segun la complejidad del documento.

## Benchmarks y rendimiento

Resultados frente al modelo base sin modificar, con las mismas peticiones y decodificacion restringida, sobre muestras de guarda de 60 registros. Metrica: coincidencia exacta de valores hoja, en puntos porcentuales, con intervalo de confianza bootstrap pareado al 95 % (10.000 remuestreos):

| Conjunto | Base | Este modelo | Delta [IC] |
|---|---|---|---|
| llmsb2_core (n=60) | 94,03 | 96,57 | +2,54 [+0,65, +5,71] |
| liquid_test (n=60) | 95,85 | 96,57 | +0,72 [-0,31, +1,72] |
| liquid_test_unseen (n=60) | 96,85 | 96,48 | -0,37 [-1,10, +0,25] |
| practice holdout30 (n=30) | 51,49 | 63,44 | +11,95 [+8,91, +15,03] |

Desglose del holdout de practica por modalidad: texto (n=7) de 72,62 a 82,14; imagen (n=16) de 53,32 a 69,19; audio (n=7) de 26,16 a 31,58. La tasa de parseo es de 1,0 en los cuatro conjuntos y ninguna peticion tardo mas de 5,1 s (en serie, una peticion en vuelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,66 mil millones de parametros, en FP16 serian necesarios aproximadamente 9,3 GB solo para pesos, mas memoria para KV cache y procesamiento multimodal.
- El autor menciona el uso de pesos FP8 con decodificacion especulativa MTP-3 como opcion de servicio, lo que reduciria el requisito de memoria de pesos a aproximadamente la mitad.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado por el autor; por tamano, es plausible en GPUs con 12-16 GB o mas en cuantizaciones reducidas, pero no se aporta dato verificado.
- Opciones de despliegue: transformers (libreria declarada); el autor menciona servicio con pesos FP8 y decodificacion especulativa MTP-3. No se confirman vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta que ninguna peticion supero los 5,1 s en modo serie con una peticion en vuelo; no se aportan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hom-extract-4b-kimi2 | 4,66 mil millones | no disponible | Extraccion JSON multimodal (texto/imagen/audio) | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4 mil millones (aprox.) | no disponible | Modelo multimodal generalista | Apache-2.0 | Hugging Face |
| Kimi-K3.1-Pro (profesor) | no disponible | no disponible | Generacion generalista usado como generador de datos | Licencia Kimi K3.1-Pro | Via Nebius Token Factory |
| GLM-5.4 (verificador) | no disponible | no disponible | Verificador de consenso en el entrenamiento | no disponible | Z.ai |

No se dispone de datos de benchmarks de modelos comparables de extraccion estructurada en la informacion proporcionada.

## Limitaciones y advertencias

- El autor lo describe como candidato de investigacion y privado hasta su liberacion por el propietario; no debe tratarse como modelo listo para produccion sin validacion propia.
- Muestras de evaluacion pequenas: el propio autor advierte que los deltas inferiores a aproximadamente 1 punto deben considerarse ruido.
- La recuperacion de elementos de arrays en liquid_test cae de 0,878 a 0,793 (25 arrays de referencia).
- La recuperacion de abstencion nula en llmsb2_core baja de 1,000 a 0,989 (88 hojas nulas de referencia), aunque sube en liquid_test (de 0,821 a 0,857).
- El rendimiento en audio es bajo en terminos absolutos (31,58 en el holdout de practica), muy inferior al de texto e imagen.
- Entrenado con solo 609 registros sinteticos distintos y una epoca; riesgo de sobreajuste a la distribucion de los datos de Kimi y del conjunto de practica.
- Los datos de entrenamiento derivan de salidas de Kimi-K3.1-Pro y Kimi-K3 bajo la licencia Kimi K3.1-Pro; el autor verifico que dicha licencia no restringe el uso de salidas para entrenamiento, pero conviene revisar los terminos antes de un uso comercial.
- Idiomas soportados no declarados; no se garantiza un comportamiento multilingue.
- Longitud de contexto no disponible; no se puede asegurar el manejo de documentos largos.
- Riesgo de alucinacion en campos no presentes, mitigado parcialmente por la abstencion nula pero no eliminado (la recuperacion de nulos no es perfecta).
- La plantilla de chat esta parcheada para que el razonamiento (etiquetas think) este desactivado por defecto; activarlo cambia el comportamiento de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akshayjoshi999/hom-extract-4b-kimi2
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Nebius Token Factory (servicio de Kimi-K3.1-Pro): no disponible en la informacion proporcionada
- Baseten (servicio de Kimi-K3): no disponible en la informacion proporcionada
- Z.ai (GLM-5.4, verificador): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
