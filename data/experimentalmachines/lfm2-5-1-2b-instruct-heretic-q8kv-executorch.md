# experimentalmachines/LFM2.5-1.2B-Instruct-heretic-q8kv-ExecuTorch

## Resumen

LFM2.5-1.2B-Instruct-heretic-q8kv-ExecuTorch es una distribucion cuantizada del modelo LFM2.5-1.2B-Instruct en su variante "heretic", empaquetada en formato ExecuTorch (.pte) por el usuario experimentalmachines. El modelo base LFM 2.5 de 1.200 millones de parametros pertenece a la familia Liquid Foundation Models de Liquid AI; esta variante concreta se ha derivado de la version modificada publicada por alpharomercoma, que aplica tecnicas de "abliteracion" o eliminacion de rechazos sobre la llamada heretic.

La aportacion tecnica principal de esta version es el uso de una cache KV cuantizada a 8 bits (en lugar de 32 bits) sobre pesos cuantizados a 4 bits mediante GPTQ, ejecutandose con el backend XNNPACK para CPU. Los ficheros .pte tienen un tamano de entre 0,80 y 0,83 GB segun la ventana de contexto (de 2.048 a 32.768 tokens) y estan pensados para inferencia en dispositivos moviles Android sin GPU.

Es relevante porque demuestra una via practica para ejecutar un LLM de 1,2B en telefonos con memoria muy limitada: la cache KV a 8 bits reduce el uso de RAM y acelera la generacion en ventanas largas manteniendo una fidelidad de distribucion muy cercana a la version de 32 bits (KL media de 0,151 frente a 0,146 en prompt held-out).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM 2.5 de Liquid AI, transformer con capas conv/attention segun la familia LFM; detalle exacto no disponible) |
| Parametros totales | 1.200 millones (segun nombre y modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 y 32.768 tokens segun el fichero .pte elegido |
| Tipos de cuantizacion | Pesos 4 bits (GPTQ, esquema 8da4w) mas cache KV en 8 bits (q8kv) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (other, con nombre de licencia lfm1.0) |
| Formato de pesos | ExecuTorch (.pte) con kernels XNNPACK y `llama::custom_quantized_sdpa` |

## Arquitectura y entrenamiento

Los ficheros distribuidos son artefactos ejecutables de ExecuTorch generados a partir de alpharomercoma/LFM2.5-1.2B-Instruct-heretic (revision 300a0717dd75). Los pesos cuantizados a 4 bits (8da4w GPTQ) son identicos a los de la version previa de 32-bit cache publicada por experimentalmachines. La innovacion concreta es que el estado de la cache KV se almacena con precision de 8 bits; el ancho de cache queda fijado internamente en cada fichero.

Los cinco ficheros cubren ventanas de 2.048, 4.096, 8.192, 16.384 y 32.768 tokens, y en todos los casos se conservan 12 de 12 primeros tokens originales en la comprobacion reportada. Los binarios se construyeron con ExecuTorch 1.5.1 y requieren esa version o superior, junto con las custom ops cuantizadas. Cinco modelos distintos con cache a 8 bits, incluido el de esta familia, tambien se han probado en x86 con ExecuTorch 1.6.0 y 1.7.0.

## Capacidades

- Generacion de texto autoregresiva sobre CPU con backend XNNPACK, disenada para ejecucion on-device en Android.
- Conversacion multi-turno con ventana configurable de 2K a 32K tokens, segun el .pte cargado.
- Cuantizacion 4-bit de pesos y cache KV 8-bit, con deteccion de contexto largo.
- Inferencia sin GPU (CPU exclusivamente), apuntando a telefono movil y entornos de baja memoria.
- Compatibilidad con las apps openweights y ExecuServe (en esta ultima, el nombre corto termina en `-q8kv`).
- Instruccion y formato conversacional heredados del modelo base herera (heretic) de alpharomercoma; capacidad de tool calling, agentes o vision no disponibles en la informacion.

## Casos de uso

- Asistente de texto en Android sin GPU: cargar el fichero `q8kv-8da4w-gptq-16k.pte` (0,81 GB) permite mantener conversaciones de hasta 16.384 tokens en un telefono de gama media, muy por encima de lo que cabria esperar en un modelo de 1,2B sin cuantizar.
- Resumen de notas o correos largos en local: la ventana de 32.768 tokens (0,83 GB) permite procesar documentos extensos manteniendo privacidad al no salir los datos del dispositivo.
- Autocompletado y reescritura de texto en aplicaciones de productividad: la cache a 8 bits acelera las respuestas 1,2-3,4 veces respecto a la de 32 bits cuando la ventana esta casi llena, segun el estudio de experimentalmachines, lo que mejora la latencia percibida en apps interactivas.
- Chatbots embebidos en apps sin conectividad: al ejecutarse con XNNPACK sobre CPU, funciona en modo avion y sin servidores propios.
- Prototipado de agentes locales con memoria de contexto: la variante heretic elimina rechazos del modelo base, lo que facilita iterar en herramientas de escritura o generacion de guiones siempre que se apliquen filtros adicionales.
- Evaluacion comparativa de cuantizacion KV: investigadores pueden comparar los ficheros 2K-32K contra la version de cache 32-bit usando la metodologia KL reportada (KL 0,151 frente a 0,146 en primer token de 141 prompts held-out).
- Integracion en pipelines de CI para validar fidelidad tras cuantizacion: los datos publicados de primer token (80,1 % frente a 79,4 %) y a lo largo de respuestas (88,6 % frente a 88,3 %) permiten establecer regresiones con sets reproducibles.

## Benchmarks y rendimiento

| Metrica (2k file, x86, ExecuTorch 1.5.1) | Cache 8-bit | Cache 32-bit |
|---|---|---|
| Held-out: primer token original conservado | 80,1 % | 79,4 % |
| Held-out: KL media | 0,151 | 0,146 |
| A lo largo de respuestas: token original conservado | 88,6 % | 88,3 % |
| A lo largo de respuestas: KL media | 0,106 | 0,107 |

Datos de velocidad medidos en un estudio de experimentalmachines sobre otros cuatro modelos (no especificos de estos ficheros): la cache de 8 bits escribio respuestas entre 1,2 y 3,4 veces mas rapido que la de 32 bits con la ventana casi llena, con mayores ganancias en ventanas largas; la lectura del prompt fue similar o ligeramente menor. Los ficheros de esta ficha no han sido cronometrados en telefono. Los numeros anteriores miden fidelidad de distribucion, no precision en tareas.

## Requisitos de hardware

- CPU con soporte XNNPACK; no se requiere GPU segun la model card.
- Memoria de fichero: de 0,80 GB (ventanas 2K a 8K) a 0,83 GB (32K); el consumo real de RAM no se indica.
- Compatible con telefono movil Android; hardware especifico no disponible.
- Requiere ExecuTorch 1.5.1 o superior, con las custom ops cuantizadas (`llama::custom_quantized_sdpa`) y kernels XNNPACK; cinco modelos con la misma tecnica probados ademas en x86 con 1.6.0 y 1.7.0.
- Opciones de despliegue: apps openweights y ExecuServe (Android).
- Latencia y throughput en dispositivo: no disponible (la card indica que no se ha medido en telefono); se reportan ganancias relativas de 1,2-3,4x frente a la cache de 32 bits en contexto casi lleno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cache KV | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-heretic-q8kv-ExecuTorch (esta ficha) | 1,2B (4-bit) | 2K-32K | 8-bit | ExecuTorch (.pte) | lfm1.0 | 0,80-0,83 GB; Android CPU |
| experimentalmachines/LFM2.5-1.2B-Instruct-heretic-ExecuTorch | 1,2B (4-bit) | 2K-32K | 32-bit | ExecuTorch (.pte) | lfm1.0 | Referencia de la que derivan los pesos |
| alpharomercoma/LFM2.5-1.2B-Instruct-heretic | 1,2B | no disponible | fp32 | safetensors (presumible) | lfm1.0 | Modelo base herera; fp32 |
| LFM2.5-1.2B-Instruct (Liquid AI) | 1,2B | no disponible | fp32 | no disponible | lfm1.0 | Original con rechazos estandar |

Los datos de rendimiento especifico de los modelos comparados no se han proporcionado; solo se dispone de la comparacion KL del propio autor entre las variantes de cache 8-bit y 32-bit.

## Limitaciones y advertencias

- La variante "heretic" es una modificacion del LFM2.5-1.2B-Instruct que elimina o debilita rechazos del modelo original; puede producir contenido inapropiado y requiere filtros de seguridad propios en produccion.
- Los resultados publicados miden fidelidad de la distribucion (KL, coincidencia del primer token) y no precision en tareas; no hay benchmarks tipo MMLU o HumanEval disponibles para esta cuantizacion.
- La cuantizacion GPTQ 4-bit introduce degradaciones frente a fp32; el propio autor reporta KL media de 0,151 en prompt held-out.
- Las pruebas se centraron en 141 prompts held-out y 1582 tokens en respuestas; es un conjunto pequeno y no garantiza comportamiento en todos los dominios.
- Los ficheros no has sido cronometrados en telefono: no hay latencia ni throughput publicados para el dispositivo objetivo.
- Idiomas soportados: no disponibles en la metadatos de Hugging Face; el modelo base es principalmente ingles.
- Licencia lfm1.0 (other); hay que revisar los terminos del LICENSE del modelo base (LFM2.5-1.2B-Instruct) antes de uso comercial, ya que la restrictividad de la licencia no se detalla en la card.
- Tamanos de ventana de 32K con cache a 8 bits aumentan el consumo de RAM; aunque el fichero es pequeno (0,83 GB), el uso efectivo en dispositivo no esta documentado.
- Requiere la version 1.5.1 o superior de ExecuTorch y las custom ops cuantizadas; entornos con versiones anteriores o sin esas ops no cargaran el modelo.

## Enlaces

- Repo Hugging Face: https://huggingface.co/experimentalmachines/LFM2.5-1.2B-Instruct-heretic-q8kv-ExecuTorch
- Modelo base herera: https://huggingface.co/alpharomercoma/LFM2.5-1.2B-Instruct-heretic
- Version previa con cache 32-bit: https://huggingface.co/experimentalmachines/LFM2.5-1.2B-Instruct-heretic-ExecuTorch
- Estudio sobre cache KV y memoria: https://experimentalmachines.org/experiments/kv-cache-apps/
- Licencia LFM1.0: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/blob/main/LICENSE
- Repo openweights: https://github.com/alpharomercoma/openweights
