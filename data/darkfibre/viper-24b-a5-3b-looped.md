# Darkfibre/Viper-24B-A5.3B-Looped

## Resumen

Viper-24B-A5.3B-Looped es un modelo de lenguaje de pesos abiertos desarrollado por Darkfibre, con 22.640.511.008 parámetros totales y 5.276.091.712 parámetros activos por token. Se trata de un Mixture-of-Experts disperso (32 expertos enrutados, top_k = 2, más un experto compartido siempre activo) construido sobre la arquitectura Dory2 Looped-MoE, que combina capas de atención lineal Gated Delta Product con seis capas de atención completa NoPE y un bucle recurrente de profundidad elástica configurable entre K = 1 y K = 4 en tiempo de inferencia.

El modelo se ha obtenido mediante dos procesos de upcycling sucesivos desde una base densa de 4B (4B -> 13B con 16 expertos -> 22.64B con 32 expertos) y está orientado a razonamiento local, análisis de seguridad defensiva (reglas YARA, auditoría estática de C11, llamadas estructuradas a herramientas) y recuperación en contextos de 8K o más. Su principal reclamo es ejecutarse en una única GPU de consumo de 16 GB (AMD RX 6800 XT) con 12,62 GiB de VRAM mediante el runtime BLACKADDER v2.5 y cuantización mixta.

La relevancia actual del modelo radica en su combinación de profundidad recurrente elástica (el usuario puede elegir entre 1, 2 o 4 pasadas sobre los mismos pesos según el coste computacional que quiera asumir) y una estrategia de caché KV denominada last_loop, que reduce el coste de contexto largo en inferencia local. La versión v1.0 es un checkpoint de publicación; el autor indica que la v1.5 está en entrenamiento en BF16 completo sobre 67,76M de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Looped-MoE (Dory2): atención lineal Gated Delta Product + 6 capas de atención completa NoPE, 23 capas MoE, profundidad recurrente elástica K = 1..4 |
| Parametros totales | 22.640.510.272 (~22,64B) |
| Parametros activos | 5.276.091.712 (~5,28B) por token |
| Longitud de contexto | 8.192 tokens verificados en v1.0 (entrenado con escalera de 16.384 tokens; extensión a 32K-64K planificada en v1.5) |
| Tipos de cuantizacion | BF16 (artefacto GGUF de 42,36 GiB); cuantización mixta S8/S4 en BLACKADDER v2.5 (tronco S8, expertos S4, KV last_loop S8) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16; 866 tensores, 45.487.753.088 bytes) |

Datos adicionales: vocabulario de 131.072 tokens con tokens especiales dedicados para etiquetas think y para llamadas a herramientas; 32 expertos enrutados con top_k = 2, expert_ff = 4096 y un experto compartido con shared_ff = 12288; SHA-256 del GGUF: ae39a7afbee12c9ac787174204a42e553a0c5faf2fa1183093dba820fa76c1ec.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de transformer con mezcla de expertos dispersa y profundidad recurrente. Las 23 capas MoE combinan capas de atención lineal Gated Delta Product (GDP) con seis capas de atención completa NoPE (sin codificación posicional). El bucle recurrente permite ejecutar K = 1, 2 o 4 pasadas sobre el mismo tronco de pesos, con condicionamiento de bucle y mezcla de costuras (seam mixing). El enrutamiento usa balanceo por sesgo libre de pérdida auxiliar (aux-loss-free bias balancing) y la caché KV last_loop almacena únicamente el último bucle, con un coste de +0,05 GiB por cada 4K de contexto en S8.

El entrenamiento de v1.0 se realizó en una pipeline de cuatro etapas sobre H200 SXM de 141 GB. Primero, un split-upcycle funcional de 16E a 32E con diferencia máxima BF16 de 0,0 y sesgo de doble despertar de -0,25. La etapa 1 (Adafactor, 18,52B parámetros entrenables) usó 106 pasos y 3,17M de tokens empaquetados sobre una mezcla de cinco sustratos (9.306 filas: OpenFrontier-10K de MIT, seguridad defensiva verificada y trazas conversacionales), con pesos K de 0,15/0,25/0,20/0,40 y entropía del router creciendo de 0,786 a 0,870. La etapa 2 extendió el contexto a 16.384 tokens mediante MoE-LoRA r=32 (563,7M parámetros entrenables, fusión BF16 sin pérdida) sobre 3.404 documentos largos (4K-36K tokens, 45% con K=4, pérdida de 1,2593 a 1,0154). La etapa 3 aplicó DPO con MoE-LoRA r=16 (198,2M parámetros, beta=0,1, 70% K=4) sobre 628 pares de preferencia verificados.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento (etiquetas think dedicadas en el vocabulario).
- Razonamiento matemático y aritmético verificado (17*23=391, 29*34=986 en las tres configuraciones K=1, K=2 y K=4).
- Generación y auditoría de código C11, incluyendo detección de desbordamiento de enteros con SIZE_MAX y compilación verificada con gcc -std=c11 -Wall -Wextra -Werror.
- Análisis de seguridad defensiva: escritura y validación de reglas YARA ejecutadas con yarac --fail-on-warnings.
- Llamada estructurada a herramientas mediante XML tool_call.
- Razonamiento multi-paso y uso de agentes (la v1.5 incluye SFT sobre AgentTrove y PentestAgent).
- Recuperación exacta en contexto largo: needle-in-a-haystack con coincidencia exacta a 3.840 y 7.936 tokens.
- Profundidad de cómputo elástica en tiempo de inferencia (K = 1 para borrador rápido, K = 2 por defecto, K = 4 para auditoría profunda).
- Capacidad multilingüe: no disponible (solo inglés declarado).

## Casos de uso

- Auditoría estática de código C en pipelines de CI/CD: el modelo genera y verifica código C11, detecta desbordamientos de enteros y puede ejecutarse en un runner con GPU de 16 GB para revisar pull requests antes de fusionar, usando K=4 para revisiones profundas.
- Generación y validación de reglas YARA en equipos de detección: el modelo produce reglas YARA y las valida con yarac --fail-on-warnings, lo que permite iterar sobre firmas de detección sin salir del entorno local.
- Análisis de vulnerabilidades y avisos CVE: la v1.5 se entrena con avisos de CVE/CIRCL, y la v1.0 ya demuestra capacidad de análisis de seguridad defensiva; útil para triaje local de informes sin enviar datos a la nube.
- Asistente de razonamiento matemático con coste controlado: con K=1 se obtienen 76,5-76,9 tok/s de decodificación para consultas rápidas, y con K=4 (34,6-35,2 tok/s) se gana precisión en problemas aritméticos y de varios pasos.
- Recuperación sobre documentación técnica extensa: la caché KV last_loop y la ventana verificada de 8K permiten búsqueda needle-in-a-haystack exacta sobre manuales, políticas o código fuente en un único equipo de consumo.
- Agentes locales con llamada a herramientas: el soporte de tool_call en XML y el razonamiento multi-paso permiten construir agentes que invocan compiladores, analizadores estáticos o scripts de pentest en entornos aislados.
- Despliegue en estaciones de trabajo con GPU AMD de gama media: al caber en 12,62 GiB de VRAM en una RX 6800 XT, es adecuado para equipos de desarrollo sin acceso a aceleradores de datacenter.

## Benchmarks y rendimiento

Los datos disponibles son mediciones en silicio real (AMD RX 6800 XT 16 GB, BLACKADDER v2.5, cuantización s8_s4, temp=0,0, 0 NaN/Inf, 33/33 completaciones limpias). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Configuración | VRAM (total 15,53 GiB) | Prefill (tok/s) | Decode (tok/s) |
|---|---|---|---|
| K = 1 (borrador rápido) | no disponible | 385-441 | 76,5-76,9 |
| K = 2 (por defecto) | 12,62 GiB (ctx=4096), 12,67 GiB (ctx=8192) | 268-326 | 54,3-55,5 (50,1 a 8K) |
| K = 4 (auditoría profunda) | no disponible | 166-199 | 34,6-35,2 |

Verificación multi-bucle: 24/24 (8/8 en K=1, 8/8 en K=2, 8/8 en K=4) incluyendo 17*23=391, 29*34=986, yarac con rc=0, gcc con rc=0, tool_call XML estructurado y auditoría de desbordamiento SIZE_MAX. Needle-in-a-haystack exacto a 3.840 tokens (52,73 tok/s) y 7.936 tokens (50,14 tok/s, 12,67 GiB VRAM).

## Requisitos de hardware

- VRAM estimada: 12,62 GiB con ctx=4096 y 12,67 GiB con ctx=8192 en cuantización mixta S8/S4 (BLACKADDER v2.5); el GGUF BF16 completo ocupa 42,36 GiB.
- GPU recomendadas: AMD RX 6800 XT 16 GB verificada en silicio real; para BF16 completo se requiere una GPU con al menos 48 GB (A6000, A100 80 GB, H100). El entrenamiento se hizo en H200 SXM de 141 GB.
- Cabe en GPU de consumo: sí, en una RX 6800 XT de 16 GB con ~2,9 GiB de margen libre; no hay datos de otras GPU de consumo.
- Opciones de despliegue: BLACKADDER v2.5 (runtime propio con soporte Vulkan/RADV); el formato GGUF es compatible con llama.cpp y Ollama, aunque no hay datos de rendimiento en esos runtimes; vLLM y TGI no tienen soporte confirmado en la información disponible.
- Latencia y throughput: 76,5-76,9 tok/s de decodificación con K=1; 54,3-55,5 tok/s con K=2; 34,6-35,2 tok/s con K=4; prefill de 166-441 tok/s según K. Caché KV last_loop con +0,05 GiB por 4K de contexto en S8.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el propio autor cita el checkpoint previo del que deriva (Apex Viper 13B-A5.3B con 16 expertos, también upcycled desde Dory2.0-4B), pero no hay cifras de rendimiento de terceros para comparar.

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viper-24B-A5.3B-Looped | 22,64B | 5,28B | 8K verificado (16K entrenado) | Apache 2.0 | GGUF en Hugging Face |
| Apex Viper 13B-A5.3B (16E) | no disponible | no disponible | no disponible | no disponible | checkpoint previo del autor |
| Dory2.0-4B | ~4B | denso | no disponible | no disponible | base del upcycling |

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Ventana de contexto verificada de 8.192 tokens en v1.0; la extensión a 32K-64K y la verificación hasta 256K están planificadas para v1.5, no disponibles todavía.
- Riesgo de alucinación no cuantificado: no hay benchmarks estándar publicados (MMLU, HumanEval, GSM8K) que permitan estimar la tasa de error.
- El modelo se ha entrenado con datos de seguridad defensiva y pentest; su uso ofensivo queda fuera del alcance previsto y debe evaluarse antes de desplegarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la verificación independiente procede de Blackfish Security Research (laboratorio no comercial).
- El rendimiento medido se limita a una única GPU AMD RX 6800 XT con el runtime BLACKADDER; no hay datos de latencia o throughput en NVIDIA, vLLM, TGI o llama.cpp.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el ecosistema de usuarios y el soporte comunitario son inexistentes.
- La cuantización S4 de los expertos puede degradar la precisión en tareas de razonamiento profundo; el propio autor recomienda K=4 para auditoría y verificación.
- El checkpoint v1.0 es una publicación intermedia mientras v1.5 está en entrenamiento; pueden aparecer cambios de comportamiento entre versiones.

## Enlaces

- Hugging Face: https://huggingface.co/Darkfibre/Viper-24B-A5.3B-Looped
- Runtime BLACKADDER: https://github.com/darkfibr/blackadder
