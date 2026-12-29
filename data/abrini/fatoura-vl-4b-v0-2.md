# ABrini/fatoura-vl-4b-v0.2

## Resumen

Fatoura-VL-4B v0.2 es un modelo de vision-lenguaje (VLM) compacto de 4.000 millones de parametros orientado a la extraccion estructurada de datos de facturas tunecinas. Lo desarrolla el autor ABrini y se obtiene mediante fine-tuning QLoRA sobre Qwen3.5-4B (en sus variantes Qwen/Qwen3.5-4B y unsloth/Qwen3.5-4B), con un dataset 100 % sintetico de 3.749 paginas de facturas degradadas.

El modelo resuelve un problema muy concreto: convertir documentos fiscales tunecinos (A4/A5 en dinares tunecinos, de una a tres paginas, en frances o biligue frances-arabe con direccion RTL, fotos degradadas, libros manuscritos, facturas de pymes/ERP y facturas de operadores de telecomunicaciones y servicios publicos) en un JSON estricto conforme al esquema InvoiceTN, con importes expresados en millimes exactos (tres decimales entre comillas, sin redondeo en coma flotante).

Su relevancia actual reside en la disponibilidad de pesos GGUF listos para llama.cpp y en las cifras declaradas por el autor: un 97,7 % de JSON valido y un 23,7 % de Document Exact Match sobre 43 facturas reales de pymes tunecinas. El autor mantiene una version posterior (v0.4) y conserva este deposito v0.2 como archivo para reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (encoder visual + proyector + LLM Qwen3.5-4B), fine-tune QLoRA sobre Qwen3.5-4B |
| Parametros totales | 4B segun el autor (dato no verificado; el recuento del Hub aparece sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M, F16 (proyector multimodal en F16) |
| Idiomas soportados | Frances y arabe (facturas biligues FR/AR con direccion RTL) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, llama-server); pesos originales del fine-tune en Unsloth no documentados en la ficha |

Ficheros GGUF publicados por el autor:

| Fichero | Tamano | Recomendacion | SHA-256 |
|---|---:|---|---|
| fatoura-vl-4b-v0.2-Q8_0.gguf | 4,30 GB (4397,0 MB) | Recomendado (calidad identica a F16, 5,3 % de errores silenciosos criticos) | d5b8e2c5e224a3aed216d94daffc91c8a07f4af613353638874205d44040f1ee |
| fatoura-vl-4b-v0.2-Q4_K_M.gguf | 2,62 GB (2685,4 MB) | Ligero, CPU e iGPU | 49550ffdc1de9906e25cb418b2a9cb403d6247811c400565bebccfa0fc9c4054 |
| fatoura-vl-4b-v0.2-mmproj-f16.gguf | 641,3 MB | Obligatorio (encoder visual + proyector en F16) | 653439f4412218f303a0420b135d88941686da803a32bc36a86bc6accfb2599a |

Es necesario descargar un fichero de pesos del LLM y, ademas, el proyector multimodal mmproj-f16.

## Arquitectura y entrenamiento

Fatoura-VL-4B v0.2 parte de Qwen3.5-4B y aplica un fine-tuning QLoRA sobre las capas de vision, el proyector y el modelo de lenguaje. El entrenamiento se realizo sobre un dataset completamente sintetico denominado synthetic_v0_2, con 3.749 paginas de facturas tunecinas degradadas; no se incluyo ninguna factura real en el conjunto de entrenamiento. El checkpoint utilizado fue checkpoint-300, tras 1,28 epocas de QLoRA en una GPU L4.

Entre los detalles metodologicos documentados por el autor figuran el reordenamiento del esquema InvoiceTN (totals, tva_breakdown y lines, en ese orden) para evitar la truncacion de totales en facturas densas, la resolucion visual de 1280 px y la alineacion estricta del patron [image, text] entre el entrenamiento con Unsloth y la inferencia con llama.cpp. Ademas, el autor declara haber seleccionado Qwen3.5-4B como base tras un benchmark zero-shot frente a Qwen3-VL-4B-Instruct sobre 43 facturas reales, con mejoras significativas en total_tva (p = 0,0001), total_ht_net (p = 0,0020) y total_ttc (p = 0,0117), y una velocidad 2,4 veces mayor.

Se incorporan campos fiscales especificos: other_taxes (tasas de telecomunicaciones, CL/RTT/FTE) y previous_balance (saldos pendientes positivos o anticipos y arrastres negativos sin confundirse con un AVOIR). No se documenta el uso de RLHF ni de DPO.

## Capacidades

- Extraccion de campos de facturas en un esquema JSON estricto (InvoiceTN), con aritmetica en millimes exactos (tres decimales entre comillas, sin coma flotante).
- Comprension de documentos A4 y A5, de una a tres paginas, en dinares tunecinos (TND).
- Lectura de facturas en frances, biligues frances-arabe con direccion RTL, fotos degradadas, libros manuscritos y facturas de pymes, ERP, operadores de telecomunicaciones y servicios publicos.
- Extraccion de campos clave: TTC, HT, TVA, impuesto de timbre, anticipos, fecha, numero de factura y desglose de TVA (tva_breakdown).
- Soporte de campos adicionales como other_taxes y previous_balance.
- Modo sin razonamiento explicito en la evaluacion (configuracion no_think); la ficha del autor menciona etiquetas think en el modelo base, no en la evaluacion.
- Invocacion mediante llama-server y cliente asociado del repositorio TerminalTN/fatoura-vl-4b.
- No se documentan capacidades de tool calling, agentes, conversacion general ni soporte de audio.

## Casos de uso

- Automatizacion contable de pymes tunecinas: procesamiento por lotes de facturas escaneadas o fotografiadas para obtener totales, desglose de TVA, impuesto de timbre y fecha en JSON estricto; el modelo esta ajustado especificamente a este tipo de documento y a estos campos.
- Conciliacion de operadores de telecomunicaciones y servicios publicos: extraccion de importes de operadores tunecinos con campos adicionales (other_taxes) y tratamiento de saldos previos; el autor declara un 6/6 en los ocho campos criticos sobre seis facturas reales de operadores y un 1/1 en un recibo.
- Digitalizacion de facturas manuscritas de pequenos comercios: el modelo incorpora la variante handwritten en su entrenamiento sintetico, con un 20,0 % de Document Exact Match sobre facturas reales de pymes en esta variante.
- Procesado de documentos biligues FR/AR con direccion RTL: util para administraciones y empresas tunecinas que emiten facturas en ambos idiomas; el modelo cubre la variante fr_ar con un 25,0 % de Document Exact Match sobre facturas reales de pymes.
- Ingesta en pipelines de datos con DuckDB: el repositorio TerminalTN/fatoura-vl-4b incluye cliente y esquema InvoiceTN, lo que permite volcar los JSON extraidos en tablas analiticas para posteriores conciliaciones y auditorias.
- Despliegue en CPU o iGPU de bajo coste: la cuantizacion Q4_K_M (2,62 GB) mas el proyector F16 (641,3 MB) permiten ejecutar el modelo en equipos sin GPU dedicada, algo adecuado para despachos o gestorias pequenas.
- Auditoria fiscal automatizada y deteccion de incoherencias aritmeticas: el modelo emite cifras exactas en millimes y el autor reporta metricas de acierto aritmetico (52,6 % con tolerancia de +-5 millimes en Q8_0), utiles para marcar facturas que requieran revision manual.

## Benchmarks y rendimiento

Los datos proceden de la ficha del autor, evaluados con llama-server a 1280 px y en modo no_think. El entrenamiento fue 100 % sintetico (checkpoint-300, 1,28 epocas de QLoRA en L4) y el conjunto de entrenamiento no contiene facturas reales.

Suite 1: 43 facturas reales de pymes tunecinas (conjunto de validacion y seleccion; n = 38 dentro de distribucion, 5 fuera de distribucion).

| Modelo (llama-server) | JSON valido (IC 95 %) | Document Exact Match (IC 95 %) | Arithmetica OK +-5m | Silenciosos criticos (TTC) | Silenciosos detalle | total_ht_net | total_tva | total_ttc | tva_breakdown |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| v0.1 Q8_0 (Qwen3-VL-4B) | 93,0 % | 18,4 % [9-33 %] | 36,8 % | 7,9 % | 2,6 % | 47,4 % | 60,5 % | 68,4 % | 42,1 % |
| v0.1 Q4_K_M (Qwen3-VL-4B) | 90,7 % | 15,8 % [7-30 %] | 31,6 % | 5,3 % | 2,6 % | no disponible | no disponible | 65,8 % | no disponible |
| v0.2 F16 (referencia, 8 GB) | 97,7 % [88-100 %] | 23,7 % [13-39 %] | 52,6 % | 5,3 % | 2,6 % | 73,7 % | 76,3 % | 76,3 % | 68,4 % |
| v0.2 Q8_0 (recomendado) | 97,7 % [88-100 %] | 23,7 % [13-39 %] | 52,6 % | 5,3 % | 2,6 % | 73,7 % | 76,3 % | 76,3 % | 71,0 % |
| v0.2 Q4_K_M (ligero) | 97,7 % [88-100 %] | 23,7 % [13-39 %] | 52,6 % | 7,9 % | 5,3 % | 76,3 % | 79,0 % | 73,7 % | 71,0 % |

Otros datos declarados por el autor:

- Ganancia de base a checkpoint-300 (prueba de McNemar emparejada): total_ttc de 44,7 % a 79,0 % (p = 0,0010); total_ht_net de 39,5 % a 73,7 % (p = 0,0044).
- Mejoras por estratos en Document Exact Match sobre facturas reales de pymes: fr_ar de 0 % a 25,0 %; degraded_photo de 12,5 % a 25,0 %; handwritten de 0 % a 20,0 %.
- Suite 2: 7 documentos reales de servicios publicos y telecomunicaciones tunecinos (6 dentro de distribucion, 1 fuera). Resultado: 6/6 en los ocho campos criticos (TTC, HT, TVA, Timbre, Avances, Date, N.º, tva_breakdown) y 1/1 en el recibo fuera de distribucion. La tabla completa de esta suite no aparece en la informacion disponible.

Transparencia metodologica declarada: la Suite 1 sirvio como conjunto de validacion real para seleccionar checkpoint-300, por lo que sus puntuaciones pueden ser ligeramente optimistas frente a una prueba ciega independiente. La Suite 2 es una evaluacion dentro de distribucion sobre un conjunto pequeno; mide la transferencia de sintetico a real con plantillas conocidas, no la generalizacion a operadores desconocidos.

## Requisitos de hardware

- VRAM para inferencia (el autor no ofrece cifras de VRAM; se indican los tamanos de fichero publicados):
  - Q8_0 (4,30 GB) mas proyector F16 (641,3 MB): entorno de 5 GB de pesos.
  - Q4_K_M (2,62 GB) mas proyector F16 (641,3 MB): entorno de 3,3 GB de pesos.
  - F16 de referencia: alrededor de 8 GB segun la tabla de benchmarks del autor.
- GPU recomendadas: no se especifican modelos concretos en la ficha; el autor indica que el entrenamiento QLoRA se realizo en una GPU L4.
- GPU de consumo: el autor recomienda explicitamente Q4_K_M para CPU e iGPU, lo que permite ejecutar el modelo en equipos sin tarjeta grafica dedicada. No se documenta ningun modelo de GPU de consumo concreto.
- Opciones de despliegue: llama.cpp mediante llama-server, con el cliente incluido en el repositorio TerminalTN/fatoura-vl-4b. No se documenta soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible. Solo se declara que Qwen3.5-4B es 2,4 veces mas rapido que Qwen3-VL-4B-Instruct en el benchmark zero-shot previo.

## Comparativa con modelos similares

| Modelo | Base | Tamano | Contexto | Document Exact Match (Suite 1) | JSON valido (Suite 1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Fatoura-VL-4B v0.2 | Qwen3.5-4B | 4B (dato del autor, no verificado) | no disponible | 23,7 % (Q8_0 y Q4_K_M) | 97,7 % | Apache 2.0 | GGUF en Hugging Face (937 descargas) |
| Fatoura-VL-4B v0.1 | Qwen3-VL-4B-Instruct | 4B (dato del autor) | no disponible | 18,4 % (Q8_0) | 93,0 % | no disponible en la informacion | GGUF en Hugging Face |
| Fatoura-VL-4B v0.4 | no disponible | 4B segun el nombre | no disponible | no disponible | no disponible | no disponible en la informacion | Version posterior recomendada por el autor (modo rapido CPU Q4_K_M, Self-Cascade nativo, errores silenciosos criticos de 0 a 2,5 %) |

Comparece tambien frente al modelo base Qwen3.5-4B sin ajustar: segun el autor, el fine-tune elevó total_ttc del 44,7 % al 79,0 % (p = 0,0010) y total_ht_net del 39,5 % al 73,7 % (p = 0,0044) sobre el conjunto de seleccion. No se dispone de datos de comparativas con otros VLM de extraccion de facturas.

## Limitaciones y advertencias

- Sesgos y generalizacion: el entrenamiento es 100 % sintetico; los resultados sobre facturas reales de pymes se midieron en el mismo conjunto usado para seleccionar el checkpoint, por lo que no constituyen una prueba ciega independiente.
- La Suite 2 (7 documentos de operadores) es de 6 elementos dentro de distribucion y 1 fuera de distribucion; las plantillas sinteticas se modelaron a partir de esas mismas maquetas reales, de modo que no mide la generalizacion a operadores desconocidos.
- Riesgo de alucinacion: el autor reporta tasas de errores silenciosos criticos del 5,3 % en Q8_0 y F16 y del 7,9 % en Q4_K_M sobre el total TTC, y del 2,6 % (Q8_0, F16) al 5,3 % (Q4_K_M) en errores silenciosos de detalle.
- Exactitud aritmetica: solo el 52,6 % de los documentos cumple la aritmetica de importes con tolerancia de +-5 millimes, incluso en las cuantizaciones recomendadas.
- Document Exact Match: 23,7 % en las tres cuantizaciones de v0.2; la salida requiere validacion posterior en produccion.
- Ambito geografico y linguistico: disenado para facturas tunecinas en TND y para frances y arabe; no se documenta comportamiento en otros idiomas, otras monedas u otras jurisdicciones fiscales.
- Estratos especialmente debiles: handwriting (20,0 %), fr_ar (25,0 %) y degraded_photo (25,0 %) en Document Exact Match sobre facturas reales de pymes.
- Version obsoleta: el propio autor indica que v0.2 se conserva como archivo y recomienda v0.4, que reduce los errores silenciosos criticos a 0-2,5 %.
- Licencia Apache 2.0: no se documentan restricciones adicionales para uso comercial en la informacion disponible.
- El tamano de 4B procede del autor; el recuento de parametros del Hub aparece sin verificar y no debe inferirse VRAM a partir de el.
- Configuracion obligatoria: es necesario cargar el proyector mmproj-f16 junto al fichero de pesos del LLM; su omision impide la inferencia multimodal.
- Requisito de resolucion visual: las evaluaciones se realizaron a 1280 px con alineacion [image, text]; no se documenta el efecto de otras resoluciones o patrones de entrada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ABrini/fatoura-vl-4b-v0.2
- Version superior recomendada por el autor: https://huggingface.co/ABrini/fatoura-vl-4b-v0.4
- Version anterior (archivo, base Qwen3-VL-4B-Instruct): https://huggingface.co/ABrini/fatoura-vl-4b-v0.1
- Repositorio de codigo (esquema InvoiceTN, aritmetica en millimes, cliente llama-server, DuckDB y CLI), etiqueta v0.2.0: https://github.com/TerminalTN/fatoura-vl-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante del modelo base usada en el fine-tune: https://huggingface.co/unsloth/Qwen3.5-4B
