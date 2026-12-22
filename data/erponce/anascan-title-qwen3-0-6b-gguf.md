# erponce/anascan-title-qwen3-0.6b-GGUF

## Resumen

Anascan title model es un ajuste fino de Qwen/Qwen3-0.6B (revisión `c1899de`) desarrollado por el usuario erponce para generar titulos cortos y utiles a partir del texto OCR de documentos escaneados. Forma parte de Anascan, una aplicacion de escaneo de documentos que se ejecuta integramente en el telefono: la app descarga el archivo GGUF una sola vez, verifica su tamano y su SHA-256 y lo ejecuta con llama.cpp sin enviar datos del documento a ningun servidor.

El modelo recibe un prompt de chat con la evidencia extraida por OCR (encabezados, emisor, fechas y lineas distintivas, como maximo 600 caracteres) y devuelve un titulo de 3 a 8 palabras en el idioma del documento que indica que es y quien lo emitio. El ajuste se realizo en dos fases: primero un LoRA supervisado (rango 16, alpha 32) sobre 26.330 pares procedentes de 10.175 documentos, y despues dos rondas de DPO con preferencias generadas por el propio modelo y filtradas por las comprobaciones de la app.

Su relevancia radica en que demuestra un flujo completo de ajuste y cuantizacion para inferencia en dispositivo con un modelo de 0,6B parametros, con licencia Apache-2.0 y pesos en GGUF Q4_K_M de 396.704.768 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-0.6B) |
| Parametros totales | 0,6B (modelo base Qwen3-0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (salida con pesos atados, importance matrix de 700 prompts de entrenamiento) |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B y conserva su arquitectura transformer. El ajuste se hizo en dos etapas. La primera fue supervisada con LoRA de rango 16 y alpha 32 aplicado a todas las proyecciones de atencion y MLP, durante una epoca sobre 26.330 pares procedentes de 10.175 documentos (1.224 de ellos paginas ilegibles), con tasa de aprendizaje 2e-4 y batch efectivo de 16; el resultado se fusiono en los pesos BF16 (version v7). La segunda etapa consistio en entrenamiento por preferencias con DPO (beta 0,1, todos los pesos, mas 0,2 veces la verosimilitud del nombre preferido) en dos rondas: el modelo genero 9 nombres por fragmento de entrenamiento y las comprobaciones del telefono junto con un pequeno evaluador entrenado con las puntuaciones de un juez seleccionaron un nombre mejor y otro peor (3.721 + 400 pares, despues 1.995 + 400 del modelo mejorado; 400 pares prefieren no devolver nombre en paginas ilegibles), con tasas de aprendizaje 3e-6 y 2e-6.

Los datos de entrenamiento provienen de FinePDFs (HuggingFaceFW/finepdfs, espanol e ingles, ODC-By 1.0), DocLayNet v1.2 (docling-project/DocLayNet-v1.2, CDLA-Permissive-1.0), paginas ilegibles generadas invirtiendo lineas de glifos girados y documentos personales sinteticos (facturas, recibos, extractos, cartas, recetas, billetes, prestamos, polizas) escritos por un modelo profesor (Qwen3.8-27B) con personas e identificadores ficticios. Los nombres de referencia los escribio ese mismo profesor a partir del texto limpio de cada documento y solo se conservaron si las comprobaciones del telefono los aceptaban frente a la evidencia que ve el modelo pequeno.

La cuantizacion se genero con `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp en la revision `11fe021`, con una importance matrix calculada sobre 700 prompts de entrenamiento.

## Capacidades

- Generacion de titulos cortos (3 a 8 palabras) para documentos escaneados a partir de texto OCR ruidoso.
- Deteccion del idioma del documento y generacion del titulo en ese mismo idioma (espanol o ingles).
- Modo de razonamiento desactivado: el prompt incluye etiquetas think vacias, de modo que la respuesta es directamente el titulo.
- Abstenion controlada: en paginas ilegibles (por ejemplo, OCR leido al reves) el modelo no devuelve nombre y la app conserva el titulo actual.
- Resistencia a inyeccion de instrucciones presente en el documento, segun la politica del prompt de sistema.
- Cumplimiento de una politica de privacidad: omite identificadores privados, direcciones, cuentas, numeros de referencia, telefonos e importes.
- Ejecucion en dispositivo con llama.cpp, sin llamadas de red.
- No dispone de tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Escaneo de documentos en el movil: la app extrae la evidencia OCR (hasta 600 caracteres) y llama al modelo para obtener un nombre de 3 a 8 palabras; en un Samsung Galaxy S22 Ultra el proceso completo tarda unos 4,7 s por pagina (3,8 s de lectura), lo que encaja con la latencia percibida por el usuario en una app movil.
- Clasificacion y archivo automatico de facturas, recibos y extractos: el modelo identifica el tipo de documento y el emisor, lo que permite agrupar archivos por proveedor o categoria sin subir datos a la nube.
- Digitalizacion de correspondencia personal: cartas, notificaciones y polizas reciben un titulo que indica emisor y asunto, respetando la politica de no incluir nombres de destinatario ni identificadores privados.
- Gestion documental en entornos con requisitos de privacidad: al ejecutarse con llama.cpp en el propio dispositivo, el modelo es adecuado para administraciones, despachos o entornos sanitarios donde el documento no puede salir del terminal.
- Deteccion de paginas mal escaneadas: cuando el OCR devuelve texto ilegible, el modelo no produce titulo y la app puede marcar la pagina para rescanear en lugar de asignarle un nombre erroneo.
- Prototipado de pipelines de OCR con modelos de menos de 1B parametros: sirve como referencia de ajuste con LoRA y DPO sobre un modelo base pequeno y de su cuantizacion con importance matrix para despliegue en ARM.
- Nombrado masivo en servidor con llama.cpp: el archivo GGUF de 396 MB permite procesar lotes de documentos en CPU con un consumo de memoria reducido, util para preprocesar archivos antes de indexarlos.

## Benchmarks y rendimiento

Evaluacion sobre 1.163 documentos reservados (633 paginas de FinePDFs, 242 de DocLayNet y 288 documentos personales generados), con el flujo de la app (primera respuesta, una correccion y comprobaciones). Un juez Qwen3.8-27B compara cada nombre con la referencia del profesor: "good" equivale a tan util como la referencia y "usable" a good o ligeramente mas vago.

| Modelo | Good | Usable | Nombrados | Paginas ilegibles nombradas |
|---|---|---|---|---|
| v7 | 53,4 % | 92,5 % | 96,2 % | 0 de 116 |
| v11 (este archivo) | 59,7 % | 95,6 % | 98,4 % | 0 de 116 |

Desglose de v11 por conjunto de documentos (good): paginas reales de PDF 53,0 % (v7 48,3 %), DocLayNet 54,6 % (v7 50,8 %), documentos personales 78,8 % (v7 66,7 %). En comparacion uno a uno, el juez prefiere v11 en 200 documentos y v7 en 99. Las palabras de los nombres de v11 que no aparecen en el documento suponen el 4,5 % (v7 6,8 %). Los nombres son algo mas largos (6,6 palabras de media frente a 5,9 en v7). La primera respuesta de este archivo cuantizado con llama.cpp obtiene un 58,7 % de good (50,5 % en el archivo de v7) y no devuelve nombre en ninguna de las 116 paginas ilegibles. El evaluador usado en entrenamiento coincide con el juez en el 83 % de las valoraciones reservadas (good o no); todas las cifras anteriores las produjo el juez, no el evaluador.

Rendimiento en dispositivo: unos 4,7 s por pagina (3,8 s de lectura) en un Samsung Galaxy S22 Ultra con el codigo llama.cpp por CPU de la app (dot product); 14,6 s por pagina con una correccion en una tableta con Snapdragon 665 y codigo ARMv8.0 generico.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q4_K_M ocupa 396.704.768 bytes (unos 378 MiB), por lo que la inferencia cabe en menos de 1 GB de memoria, incluido el contexto.
- GPU recomendadas: no requiere GPU; el caso de uso principal es CPU movil ARM. En escritorio puede ejecutarse en CPU o en cualquier GPU consumer con llama.cpp.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM libre, aunque no es su escenario objetivo.
- Opciones de despliegue: llama.cpp (libreria declarada), Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` indica compatibilidad con endpoints de tipo API de chat.
- Latencia y throughput: aproximadamente 4,7 s por pagina en un Galaxy S22 Ultra y 14,6 s en una tableta Snapdragon 665, medidos con el codigo de la app. Throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anascan title (Qwen3-0.6B fine-tuned) | 0,6B | no disponible | Nombrado de documentos OCR en dispositivo | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible en la informacion | Modelo generalista de chat y razonamiento | Apache-2.0 | Hugging Face |
| Modelos de 0,5B-1B generalistas (p. ej. familia Qwen3) | 0,5B-1B | no disponible | Proposito general | Apache-2.0 en Qwen3-0.6B | Hugging Face |

La comparativa se limita al modelo base, ya que la informacion disponible no incluye datos de otros ajustes finos especializados en nombrado de documentos. Frente a Qwen3-0.6B, este ajuste restringe la salida a titulos de 3 a 8 palabras, aplica una politica de privacidad y abstenion en paginas ilegibles, y esta cuantizado especificamente para llama.cpp con importance matrix.

## Limitaciones y advertencias

- Los nombres se basan solo en los aproximadamente 600 caracteres de evidencia que selecciona la app; con mas texto del documento el modelo podria obtener mejores resultados.
- El entrenamiento por preferencias produce ocasionalmente errores ortograficos (por ejemplo, un numero escrito como "2 0 1 9"); las comprobaciones de la app detectan algunos, pero no todos.
- La model card original aparece truncada en la seccion de limitaciones, por lo que pueden existir advertencias adicionales no recogidas aqui.
- El modelo esta especializado en nombrado de documentos: no es adecuado para generacion libre, codigo, matematicas ni tareas de agente.
- Solo cubre espanol e ingles; otros idiomas no estan soportados de forma explicita.
- Riesgo de alucinacion acotado pero presente: un 4,5 % de las palabras de los nombres de v11 no aparecen en el documento.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento tienen licencias propias (ODC-By 1.0 para FinePDFs, CDLA-Permissive-1.0 para DocLayNet) que conviene revisar segun el uso previsto.
- En produccion es recomendable mantener las comprobaciones de la app (verificacion de que el nombre esta fundamentado en el documento, ausencia de numeros no presentes y no eco de las instrucciones) y la peticion de correccion.

## Enlaces

- Hugging Face: https://huggingface.co/erponce/anascan-title-qwen3-0.6b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B (revision `c1899de`)
- FinePDFs: https://huggingface.co/datasets/HuggingFaceFW/finepdfs
- DocLayNet v1.2: https://huggingface.co/datasets/docling-project/DocLayNet-v1.2
- llama.cpp: https://github.com/ggerganov/llama.cpp (revision `11fe021` para la conversion y cuantizacion)
