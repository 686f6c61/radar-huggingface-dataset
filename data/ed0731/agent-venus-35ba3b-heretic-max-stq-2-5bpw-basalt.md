# ED0731/Agent-Venus-35BA3B-Heretic-Max-STQ-2.5bpw-Basalt

## Resumen

Agent-Venus-35BA3B-Heretic-Max-STQ-2.5bpw-Basalt es una cuantizacion no oficial, empaquetada en formato Basalt (26,49 GB), del modelo Agent-Venus 35B A3B Heretic Max en GGUF BF16 publicado por T1BS, a su vez derivado de inclusionAI Agent-Venus-35BA3B. Se trata de un modelo multimodal de tipo imagen-texto-a-texto con arquitectura MoE (etiquetada como qwen4_moe), orientado al uso de herramientas (tool-use) y a flujos de agente. El autor de la conversion es ED0731.

El paquete destaca por comprimir los expertos enrutados a 2,5 bits por peso mediante STQ PAIR1 sin calibrar, manteniendo otros componentes en precision mixta, de modo que el conjunto puede ejecutarse en equipos con poca VRAM (probado en una RTX 5050 Laptop con 8 GB de VRAM, 16 GB de RAM y almacenamiento NVMe) gracias a que Basalt transfiere parte de los pesos desde SSD. Incluye perfiles de ejecucion con contextos de 4.096 hasta 409.600 tokens, vision, decodificacion especulativa (MTP y DFlash2) y una API compatible con OpenAI.

Su relevancia es practica: demuestra que un modelo MoE de 35B totales con vision y soporte de herramientas puede servirse en hardware de consumo mediante cuantizacion agresiva y streaming desde disco. No obstante, es una conversion derivada con comportamiento de rechazo modificado y sin evaluaciones de precision publicadas para esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag qwen4_moe), multimodal imagen-texto-a-texto, con MTP y DFlash2 como drafters |
| Parametros totales | 35B (segun denominacion del modelo; no se detalla el desglose) |
| Parametros activos | A3B (aproximadamente 3B activos, segun la denominacion) |
| Longitud de contexto | 4.096 tokens en los perfiles quality y fast; 8.192 en publisher; hasta 409.600 en long |
| Tipos de cuantizacion | STQ PAIR1 uniforme sin calibrar a 2,5 bits por peso en expertos enrutados; precision mixta en el resto de componentes; KV cache INT8 (perfiles quality/fast/publisher) o NVFP4 (perfil long) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete Basalt (26,49 GB), derivado de GGUF BF16; requiere Basalt v0.12.0 para Linux x64 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con componente de vision y salida imagen-texto-a-texto, segun las etiquetas y la procedencia del modelo. La cuantizacion aplica STQ PAIR1 a 2,5 bits por peso de forma uniforme y sin calibracion sobre los expertos enrutados; el resto de componentes (tokenizer, vision, MTP y DFlash2) se toman del paquete donante Qwen4-35B-A3B-STQ-Basalt y se mantienen en precision mixta. MTP es el mecanismo de decodificacion especulativa activo por defecto en la configuracion probada.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineamiento (RLHF/DPO) del modelo original inclusionAI Agent-Venus-35BA3B, ni sobre las modificaciones de comportamiento (refusal) introducidas en la variante Heretic Max. Esta ficha solo puede documentar la cadena de derivacion y los detalles del empaquetado Basalt.

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto con salida de texto (pipeline image-text-to-text).
- Razonamiento con modo de pensamiento configurable: los perfiles fijan el nivel de razonamiento (low en quality/fast, xhigh en publisher).
- Uso de herramientas y function calling (etiqueta tool-use), base para flujos de agente.
- Procesamiento de contextos muy largos: el perfil long admite hasta 409.600 tokens con KV cache NVFP4.
- Vision local: componente de vision incluido, con opcion de ejecutarse en CPU si la VRAM libre es limitada (se reduce el contexto a 1.024 tokens en ese caso).
- Decodificacion especulativa mediante MTP y DFlash2 para acelerar la generacion.
- Servidor con API compatible con OpenAI en `/v1` en la interfaz local `http://127.0.0.1:8080/`.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes y texto y puede gestionar conversaciones de varios turnos; con los perfiles de 4.096 u 8.192 tokens es adecuado para sesiones de soporte con capturas o documentos adjuntos.
- Analisis de documentos extensos en local: el perfil long permite introducir hasta 409.600 tokens, util para revisar codigo, informes o expedientes largos en una estacion de trabajo con GPU de consumo.
- Automatizacion de agentes con herramientas: el soporte de tool-use y el nivel de razonamiento xhigh del perfil publisher lo hacen apto para orquestar llamadas a APIs y pasos multiples, siempre con aprobacion humana en acciones consecuentes.
- Asistentes de programacion con contexto de repositorio: el perfil publisher (8.192 tokens) o long permiten cargar fragmentos grandes de codigo y mantener el contexto entre iteraciones.
- Prototipado e investigacion en hardware modesto: la cuantizacion a 2,5 bpw y el streaming desde SSD permiten probar un MoE de 35B en un portatil con 8 GB de VRAM para evaluar comportamiento de agentes antes de desplegar en servidor.
- Despliegue de API local compatible con OpenAI: el servidor Basalt expone `/v1`, lo que facilita integrar el modelo en pipelines existentes sin reescribir clientes.
- Pruebas de recuperacion en ventanas largas: el perfil long puede usarse para experimentos de agujas en un pajar o busqueda dentro de contextos de cientos de miles de tokens, con la cautela de que solo se ha medido un caso sintetico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es una prueba sintetica local: con el perfil long se leyeron 400.057 tokens de prompt en 244,9 segundos, se recupero un codigo cercano al inicio y se generaron 256 tokens a 37,0 tokens/s, con el razonamiento desactivado. El propio autor advierte de que una unica prueba de recuperacion no demuestra razonamiento fiable a lo largo de toda la ventana y que las prestaciones en otras GPU no estan verificadas.

## Requisitos de hardware

- Tamano del paquete: 26,49 GB en disco (formato Basalt), con transferencia de parte de los pesos desde SSD.
- Configuracion probada: RTX 5050 Laptop con 8 GB de VRAM, 16 GB de RAM y NVMe; Basalt hace streaming de pesos desde el almacenamiento.
- El perfil long (409.600 tokens con KV cache NVFP4) requiere suficiente memoria de GPU libre; no se especifica el minimo exacto.
- Con poca VRAM libre, algunos perfiles degradan a un contexto de 1.024 tokens y ejecutan la vision en CPU.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) ni capacidades de otras tarjetas; el autor indica que no estan verificadas.
- Despliegue: Basalt v0.12.0 para Linux x64 con su directorio de datos; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este empaquetado.
- Rendimiento medido solo en la configuracion de prueba: 37,0 tokens/s en generacion y 244,9 s para 400.057 tokens de prompt en el perfil long; latencia y throughput en otras GPU no disponibles.
- La ejecucion se lanza con `bash run-venus.sh quality|fast|publisher|long` tras exportar `BASALT_HOME` y verificar el checksum con `sha256sum`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ED0731/Agent-Venus-35BA3B-Heretic-Max-STQ-2.5bpw-Basalt | 35B totales / A3B activos | 4.096 a 409.600 segun perfil | Apache 2.0 | Basalt (26,49 GB), STQ 2,5 bpw | Conversion cuantizada no oficial, probada en RTX 5050 Laptop de 8 GB |
| T1BS/Agent-Venus-35BA3B-Heretic-max-GGUF | 35B totales / A3B activos (no detallado) | no disponible | no disponible | GGUF BF16 | Modelo base de esta conversion; precision original, mayor tamano |
| inclusionAI/Agent-Venus-35BA3B | 35B totales / A3B activos | no disponible | no disponible | no disponible | Modelo original del que deriva Heretic Max |
| florian862-art/Qwen4-35B-A3B-STQ-Basalt | 35B totales / A3B activos | no disponible | no disponible | Basalt | Paquete donante de tokenizer, vision, MTP y DFlash2, no se ha encontrado en la busqueda web |

No hay datos de rendimiento comparativos publicados para ninguna de estas variantes en la informacion disponible.

## Limitaciones y advertencias

- Comportamiento de rechazo modificado: el autor advierte de que esta derivada modifica las politicas de rechazo del modelo original; conviene revisar las salidas y exigir aprobacion humana para acciones consecuentes ejecutadas mediante herramientas.
- Las puntuaciones del modelo original no garantizan la precision de esta conversion cuantizada a 2,5 bits por peso sin calibrar.
- La cuantizacion STQ PAIR1 uniforme y sin calibracion en los expertos enrutados puede degradar tareas sensibles a precision numerica; no hay evaluaciones publicadas de esa perdida.
- El rendimiento con contextos muy largos solo se ha probado en un caso sintetico de recuperacion; no hay evidencia de razonamiento fiable en toda la ventana de 409.600 tokens.
- Requiere Basalt v0.12.0 para Linux x64; no se documentan otros sistemas operativos ni runtimes.
- Con memoria libre insuficiente, el contexto se reduce automaticamente a 1.024 tokens y la vision pasa a CPU, lo que cambia el comportamiento esperado.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingue.
- Sin datos sobre sesgos conocidos ni tasas de alucinacion para esta conversion.
- Licencia Apache 2.0 en el paquete, pero deben revisarse `LICENSE` y `NOTICE` del repositorio por las condiciones heredadas del modelo base y del paquete donante.
- El modelo tiene 0 descargas y 0 likes en Hugging Face; no existe validacion comunitaria independiente.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/ED0731/Agent-Venus-35BA3B-Heretic-Max-STQ-2.5bpw-Basalt
- Modelo base GGUF BF16: https://huggingface.co/T1BS/Agent-Venus-35BA3B-Heretic-max-GGUF
- Modelo original inclusionAI Agent-Venus-35BA3B: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Paquete donante Qwen4-35B-A3B-STQ-Basalt: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
- Mediciones locales citadas por el autor: archivo `venus-400k.csv` en el repositorio (https://huggingface.co/ED0731/Agent-Venus-35BA3B-Heretic-Max-STQ-2.5bpw-Basalt/blob/main/venus-400k.csv)
- Licencia y avisos: `LICENSE` y `NOTICE` en el repositorio (https://huggingface.co/ED0731/Agent-Venus-35BA3B-Heretic-Max-STQ-2.5bpw-Basalt)
