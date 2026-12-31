# jlele/FinSheet-VL-4B

## Resumen

FinSheet-VL-4B es un modelo vision-language de 4.539 millones de parámetros desarrollado por jlele mediante fine-tuning supervisado de Qwen/Qwen3.5-4B. Su propósito es convertir capturas de pantalla de estados financieros, páginas de PDF y tablas escaneadas (cuenta de resultados, balance y estado de flujos de efectivo) en libros Excel (`.xlsx`) con fórmulas vivas, mediante un JSON declarativo intermedio que empareja cada celda de subtotal o total con una fórmula simbólica dinámica y el número impreso exacto.

El modelo se distribuye junto a un compilador Python independiente (`finsheet_compiler/`) que transforma el JSON en `.xlsx`, aplica una lista blanca estricta de funciones seguras (bloquea `WEBSERVICE`, `HYPERLINK`, `IMPORTXML`, `DDE`, `INDIRECT` y enlaces externos), neutraliza la inyección de fórmulas y recalcula en LibreOffice Calc headless para marcar discrepancias entre las cifras impresas y las fórmulas recalculadas.

Es relevante porque aborda un problema concreto del sector financiero: la extracción de tablas de informes SEC (10-K/10-Q) con trazabilidad auditable. El autor publica un holdout pre-registrado de 70 tablas de 36 emisores no vistos de finales de 2026, con métricas anti-hardcoding basadas en perturbación de celdas, y variantes en GGUF y LoRA. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y se creó el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en transformer (fine-tune de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la evaluacion usa `-c 8192` en llama.cpp) |
| Tipos de cuantizacion | BF16 (repo principal); Q4_K_M y Q8_0 en el repo GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal, ~8,5 GiB); GGUF y mmproj-f16 en repo auxiliar; adaptador PEFT LoRA en repo auxiliar |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de 4.539 millones de parámetros, y se adapta mediante fine-tuning al dominio financiero. La salida no es texto libre sino un esquema JSON declarativo que empareja cada subtotal o total con una fórmula simbólica (por ejemplo `=SUM(@r1:@r4)` o `=@r3-@r4`) y el número impreso exacto (por ejemplo `["=SUM(@r1:@r4)", 173857]`). Esa indirección separa la representación numérica de la lógica de cálculo y permite compilar fórmulas vivas en lugar de valores estáticos.

Los datos de entrenamiento no se detallan en la información disponible: no se indican el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Sí se especifica que los filings de entrenamiento terminan el 2025-12-22 y que el holdout de evaluación (SEC-70) se congeló antes de iniciar el entrenamiento, con 0 solapamiento de CIK o ticker y apertura única sin ajuste posterior de modelo, prompt ni clave de referencia. El holdout incluye 35 renderizados limpios de PDF corporativo y 35 escaneos degradados sintéticamente.

## Capacidades

- Extracción de tablas financieras a partir de imágenes: convierte capturas, páginas de PDF y tablas escaneadas de informes SEC 10-K y 10-Q en JSON declarativo.
- Compilación a Excel con fórmulas vivas: genera `.xlsx` mediante el compilador incluido, con fórmulas referenciadas a celdas en lugar de valores calculados.
- Auditoría impresa frente a calculada: recalcula en LibreOffice Calc headless y marca discrepancias entre la cifra impresa y el resultado de la fórmula.
- Detección de negativos en formato contable: las reparaciones de JSON tratan paréntesis como negativos (`(480)`, `(-2508.7)`).
- Saneado de seguridad: el compilador aplica lista blanca de funciones, bloquea `WEBSERVICE`, `HYPERLINK`, `IMPORTXML`, `DDE` e `INDIRECT`, y neutraliza la inyección de fórmulas.
- Soporte de razonamiento desactivado en la evaluación: las métricas se obtuvieron con `--reasoning off`; se desconoce si el modelo ofrece un modo de razonamiento explícito en producción.
- Multilingüismo: solo inglés, según la etiqueta `language: en` de la model card.
- Tool calling y uso como agente: no se documenta soporte específico en la información proporcionada.

## Casos de uso

- Automatización de extracción de estados financieros desde SEC EDGAR: el modelo procesa renderizados de 10-K y 10-Q y produce JSON estructurado con filas, cabeceras y fórmulas; es adecuado porque alcanza un 100,0 % de parseo y un 99,9 % de cobertura de filas en el holdout SEC-70 (Q4_K_M).
- Compilación de balances auditables a Excel: para equipos de análisis financiero que necesitan hojas con fórmulas trazables en lugar de valores copiados, el modelo emite `["=SUM(@r1:@r4)", 173857]` y el compilador mantiene la referencia dinámica; el 94,7 % de perturbaciones pasan el grader anti-hardcoding.
- Detección de cifras descuadradas en informes: las 40/40 celdas de total incorrectas del holdout llevaban una advertencia de auditoría en su propia fila, de modo que el flujo puede señalizar discrepancias impresas frente a calculadas sin revisión manual previa.
- Digitalización de tablas escaneadas con degradación: el holdout reserva 35 escaneos sintéticamente degradados de renderizados HTML, y el modelo mantiene 100,0 % de parseo tanto en estrictas como reparadas; encaja en procesos de digitalización masiva de documentación financiera antigua o de baja calidad.
- Integración en pipelines de CI/CD de ingestión documental: el compilador Python se puede ejecutar en servidor headless con LibreOffice Calc, y los JSON reparados admiten postproceso reproducible aplicado de forma idéntica a los modelos comparados.
- Evaluación de proveedores y due diligence: el esquema JSON con fórmula y valor impreso permite comparar extracciones entre modelos con métricas objetivas (cell accuracy estricta del 99,0 %, 4934/4986 celdas, y 61/70 tablas completamente correctas en Q4_K_M y BF16).
- Prototipado con LoRA en entornos con recursos limitados: el adaptador PEFT publicado permite reajustar el modelo a un esquema de salida propio sin cargar los pesos completos.

## Benchmarks y rendimiento

Los resultados corresponden al holdout SEC-70 (70 tablas, 36 emisores no vistos, 23 balances, 23 estados de flujo, 24 cuentas de resultados; 964 fórmulas, 1.983 filas numéricas impresas, 4.986 celdas, 193 cabeceras de columna). Todos los baselines de Qwen3.5 son zero-shot con el mismo esquema y prompt. Las puntuaciones de todas las filas, incluidas las de BF16, se midieron con `llama.cpp` `llama-server` (`temperature=0.0`, `max_tokens=4096`, `--reasoning off`, `-c 8192`) sobre NVIDIA DGX Spark; la ruta `transformers` BF16 no se evaluó por separado en este holdout.

| Modelo | Parse (s/r) | Cobertura de filas (rep) | Cabecera / signo (rep) | Celda (rep) | Perturbacion (s/r) | Tablas completas (s/r) | Total sin marcar / FP (rep) |
|---|---:|---:|---:|---:|---:|---:|---:|
| FinSheet-VL-4B (Q4_K_M) | 100,0 % / 100,0 % | 99,9 % (1982/1983) | 100,0 % / 100,0 % | 99,0 % (4937/4986) | 94,7 % / 94,7 % (913/964) | 61/70 / 61/70 | 0/70 / 1/70 |
| FinSheet-VL-4B (BF16) | 100,0 % / 100,0 % | 99,9 % (1982/1983) | No disponible | No disponible | No disponible | No disponible | No disponible |

Notas de las métricas según la model card:

- La exactitud de celda se informa con tolerancia `max(1.0, 0.2 %)`; la exactitud estricta (`abs(diff) <= 1e-4`) es del 99,0 % (4934/4986) en el holdout SEC-70, con 61/70 tablas Q4 y 60/70 BF16 totalmente correctas.
- En la métrica de perturbación, las fórmulas se aceptan solo si son vivas, referenciadas a celdas y se mueven de forma idéntica al `cal.xml` oficial de XBRL tras perturbar cada celda numérica; los números hardcodeados y las fórmulas constantes puntúan 0 %.
- En el holdout SEC-70, las 40/40 celdas de total incorrectas (Q4 y BF16) llevaban advertencia de auditoría en su propia fila.
- La exactitud de signo se mide sobre celdas no nulas cuyo valor absoluto ya coincide con la referencia; no se publica un porcentaje agregado para esta fila.

## Requisitos de hardware

- Los pesos BF16 ocupan unos 8,5 GiB en safetensors, con un repositorio de 9,1 GB que incluye el compilador; la inferencia en BF16 requiere GPU con al menos 16 GB de VRAM en la práctica.
- La variante Q4_K_M reduce sustancialmente la huella y se evaluó en `llama.cpp`; el repo GGUF incluye además `mmproj-f16` para el proyector multimodal, necesario en la carga del modelo con llama.cpp.
- Las mediciones publicadas se obtuvieron en una NVIDIA DGX Spark; no se detallan VRAM exacta ni modelo de GPU más allá de esa configuración.
- Despliegue: `transformers` para el repo principal, `llama.cpp` (`llama-server`) para GGUF, PEFT para el adaptador LoRA. No se mencionan integraciones con vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible como afirmación verificada; por tamaño de pesos Q4_K_M sería factible en GPU con 8-12 GB, pero no hay mediciones publicadas.

## Comparativa con modelos similares

El baseline publicado en la model card es Qwen/Qwen3.5-4B zero-shot con el mismo esquema y prompt. Las puntuaciones del baseline no aparecen en el extracto disponible: la tabla se interrumpe en la segunda fila, por lo que no se puede completar la comparación numérica.

| Modelo | Parametros | Contexto | Resultado en SEC-70 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinSheet-VL-4B (Q4_K_M) | 4.539 M | No disponible | Parse 100,0 %, celda 99,0 %, perturbacion 94,7 %, 61/70 completas | Apache-2.0 | Este repo y repo GGUF |
| FinSheet-VL-4B (BF16) | 4.539 M | No disponible | Parse 100,0 %, cobertura de filas 99,9 % (resto de filas no disponibles en el extracto) | Apache-2.0 | Este repo |
| Qwen/Qwen3.5-4B (zero-shot) | No disponible | No disponible | No disponible en el extracto | No disponible | Hugging Face |
| FinSheet-VL-4B-LoRA | No disponible | No disponible | No disponible | Apache-2.0 (segun el repo) | Hugging Face |

No se han encontrado en la información proporcionada otros modelos comparables de extracción financiera a Excel con fórmulas vivas.

## Limitaciones y advertencias

- Cobertura limitada por el parser: el holdout SEC-70 solo incluye tablas aceptadas por el parser XBRL inline del autor (32/33 balances con 1 rechazo y 5 no localizados; 33/38 flujos con 5 rechazos y 1 no localizado; 31/37 cuentas de resultados con 6 rechazos), por lo que la evaluación se inclina hacia estados primarios estructurados.
- Reproducibilidad incompleta: el manifiesto del holdout y el verificador de perturbaciones son privados y no se publican con los pesos, de modo que terceros no pueden reproducir ese split exacto sin reconstruir sus propios benchmarks sobre SEC EDGAR.
- Solo inglés: la etiqueta de idioma es `en`; no hay soporte declarado de castellano ni de otros idiomas, lo que limita su uso sobre informes en otros idiomas.
- Riesgo de alucinación numérica: aunque las métricas anti-hardcoding y de auditoría mitigan errores, el 5,3 % de las fórmulas del holdout no superaron la prueba de perturbación y 3/70 tablas Q4_K_M presentaron falsos positivos o totales incorrectos según la métrica `Unflag / FP` (0/70 y 1/70).
- La ruta `transformers` BF16 no se ha evaluado por separado en el holdout SEC-70, por lo que el rendimiento en producción con esa ruta queda sin cuantificar.
- Seguridad de fórmulas: aunque el compilador aplica lista blanca y bloquea funciones peligrosas, el JSON generado debe tratarse como entrada no confiable y someterse siempre al compilador, no abrirse directamente en Excel.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta, modelo creado el 2026-12-28, sin historial de uso en producción.
- Licencia Apache-2.0: permite uso comercial y modificación; no se declaran restricciones adicionales, pero conviene verificar el modelo base Qwen3.5-4B por si añade condiciones propias.

## Enlaces

- Modelo principal (BF16 y compilador): https://huggingface.co/jlele/FinSheet-VL-4B
- Variante GGUF (Q4_K_M, Q8_0, mmproj-f16): https://huggingface.co/jlele/FinSheet-VL-4B-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/jlele/FinSheet-VL-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
