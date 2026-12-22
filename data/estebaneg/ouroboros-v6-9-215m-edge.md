# Estebaneg/Ouroboros-v6.9-215M-Edge

## Resumen

AFT-Ouroboros v6.9 215M Edge es un modelo de generacion de texto de 215,90 millones de parametros (199,12M densos) desarrollado por Esteban Natanael Gonzalez bajo el proyecto AFT_Ouroboros. Se presenta como una "research preview" de la linea Cycle 4F con cuantizacion Q8_ALL, disenada para ejecutarse en CPUs de muy bajo consumo sin GPU ni instrucciones AVX2, incluyendo procesadores x86-64 con SSE2 estricto.

El modelo emplea una arquitectura hibrida 3:1 que combina recurrencia lineal de estado acotado con atencion de ventana deslizante de 256 tokens, repartida en 16 capas con dimension oculta de 768. Su vocabulario BPE de 32.768 tokens esta orientado al espanol y a las matematicas, y el autor lo certifica en un Intel Celeron N4020 (4 GiB de RAM) con un rendimiento medido de 24,40 tok/s en 2 hilos y 15,47 tok/s en 1 hilo.

Su relevancia actual radica en demostrar inferencia determinista bit-exacta y de huella de memoria acotada (245,46 MiB de VmRSS) en hardware extremadamente limitado, un nicho poco cubierto por los modelos de frontera. La distribucion incluye pesos cuantizados en formato propietario .ouro6, tokenizador y un binario CLI para Linux x86-64 SSE2, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida 3:1: recurrencia lineal de estado acotado + atencion de ventana deslizante (W=256), 16 capas, d=768 |
| Parametros totales | 215,90M (199,12M densos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; ventana de atencion deslizante de 256 tokens combinada con estado recurrente |
| Tipos de cuantizacion | Q8_ALL (unica publicada) |
| Idiomas soportados | Espanol (foco principal) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | .ouro6 (formato propietario); tokenizador en JSON |

## Arquitectura y entrenamiento

La arquitectura es un hibrido 3:1 de 16 capas con dimension oculta d=768 que alterna recurrencia lineal de estado acotado (tres bloques recurrentes por cada bloque de atencion) con atencion de ventana deslizante de 256 tokens. Este diseno busca mantener una huella de memoria constante durante la generacion, evitando el crecimiento del KV cache tipico de la atencion completa. El tokenizador es un BPE de 32.768 tokens entrenado con enfasis en espanol y contenido matematico.

El autor reporta una prueba de retencion en contexto fuera de la ventana de atencion ("non-sink", BETA-719) a distancia de 326 tokens con +8,7472 nats de ventaja (razon de verosimilitud de 6.292,83x), lo que sugiere que el estado recurrente conserva informacion mas alla de la ventana deslizante. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre el uso de RLHF, DPO o tecnicas de alineacion. La model card indica que la metodologia de entrenamiento, las recetas de optimizacion, los datasets curados y los pesos maestros en precision completa no se distribuyen y permanecen bajo propiedad intelectual privada del proyecto.

## Capacidades

- Generacion de texto en espanol e ingles, con foco principal en espanol.
- Razonamiento matematico basico y resolucion de problemas aritmeticos paso a paso (el ejemplo de la model card es un problema de resta con tornillos).
- Razonamiento estructurado basico y composicion aritmetica, con brechas conocidas en escenarios especificos.
- Recuperacion de informacion en contexto fuera de la ventana de atencion gracias al estado recurrente.
- Ejecucion determinista bit-exacta entre configuraciones monohilo y multihilo.
- Inferencia en CPU x86-64 con SSE2 estricto, sin requerir GPU ni AVX2.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Inferencia en dispositivos de borde sin GPU: el modelo esta certificado en un Intel Celeron N4020 con 4 GiB de RAM y 245,46 MiB de VmRSS, lo que permite desplegarlo en mini-PCs, Raspberry Pi alternativos x86 o terminales de bajo coste donde no cabe ningun modelo de miles de millones de parametros.
- Aplicaciones educativas de matematicas basicas en espanol: el vocabulario BPE esta orientado a espanol y matematicas, y el ejemplo de quickstart resuelve problemas aritmeticos paso a paso, lo que encaja en tutores escolares offline.
- Sistemas embebidos con requisitos de determinismo: la paridad bit-exacta 1T == 2T (fingerprint 00000d9501112ed9) lo hace adecuado para entornos donde la reproducibilidad de la salida es un requisito, como auditorias o pruebas de regresion.
- Prototipado de investigacion en arquitecturas hibridas: al ser una research preview con pesos abiertos y Apache 2.0, permite estudiar el comportamiento de la recurrencia lineal combinada con atencion deslizante en tareas de recuperacion en contexto largo.
- Generacion de texto offline en entornos aislados: el binario CLI Linux x86-64 SSE2 y el formato .ouro6 permiten ejecutar el modelo sin dependencias de frameworks pesados ni acceso a red.
- Evaluacion de cuantizacion Q8 en silicio limitado: el modelo sirve como banco de pruebas para medir throughput (15,47 tok/s en 1 hilo, 24,40 tok/s en 2 hilos) y memoria en CPUs sin extensiones vectoriales modernas.
- Filtrado o clasificacion de texto corto en espanol: con 215M de parametros y contexto acotado, puede emplearse en tareas de etiquetado o generacion de respuestas breves en pipelines locales.

## Benchmarks y rendimiento

Los datos publicados son mediciones de ejecucion en hardware, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K no aparecen en la informacion disponible).

| Metrica | Resultado | Protocolo |
|---|---|---|
| Throughput 1 hilo | 15,47 tok/s | Motor nativo SSE2 estricto, Intel Celeron N4020 |
| Throughput 2 hilos | 24,40 tok/s | Motor nativo SSE2 estricto, Intel Celeron N4020 |
| Memoria fisica (VmRSS) | 245,46 MiB | Proceso completo con pesos Q8_ALL cargados |
| Paridad 1T == 2T | PASS (bit-exacto) | Fingerprint determinista 00000d9501112ed9 |
| BETA-719 (dist=326, non-sink) | +8,7472 nats (6.292,83x) | Recuperacion de aguja fuera de ventana sink |
| Auditoria Unseen 12-Axis | 6/12 (S1) / 9/12 (S1 a S2) | 100% prompts no vistos (blackbox_sha256: 2e0034d3e787730c...) |

No se han publicado resultados de benchmarks academicos estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MiB (ejecucion en CPU). En disco, los pesos Q8_ALL ocupan 233,22 MiB y el proceso completo alcanza 245,46 MiB de VmRSS.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU x86-64 con SSE2 estricto.
- Cabe en consumer GPU: no procede; el binario publicado es un CLI Linux x86-64 SSE2 y no se distribuyen pesos en formatos para GPU (safetensors, GGUF).
- Hardware de referencia certificado: Intel Celeron N4020 (2C/2T, 4 GiB DDR4), sin instrucciones AVX, AVX2, FMA ni SSE4.
- Opciones de despliegue: binario CLI propietario `ouroboros_cli_linux_x86_64_sse2` (88 KiB) con formato .ouro6 y tokenizador JSON. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15,47 tok/s en 1 hilo y 24,40 tok/s en 2 hilos sobre Celeron N4020; no se reportan latencias en otro hardware.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. Los modelos de ~200M de parametros mas conocidos (por ejemplo, variantes de SmolLM o Qwen de tamano reducido) no aparecen referenciados en la model card, y no se dispone de datos de benchmarks comunes que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AFT-Ouroboros v6.9 215M Edge | 215,90M (199,12M densos) | Ventana deslizante 256 + estado recurrente | Apache 2.0 | Pesos Q8 .ouro6 + CLI SSE2 |
| Alternativas de ~200M | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo compacto de investigacion (215,90M): el autor indica explicitamente que no compite con modelos de frontera de miles de millones de parametros en conocimiento enciclopedico general ni en programacion compleja.
- Brechas conocidas en la auditoria Unseen 12-Axis: 3/12 residuales (F4-02, F4-05, F4-12) con errores en composicion aritmetica y formato fuera de distribucion.
- Dominio linguistico limitado: entrenado con foco principal en espanol; el rendimiento en otros idiomas es limitado, incluido el ingles pese a estar listado.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; al ser un modelo pequeno y de investigacion, la generacion de contenido no verificado es esperable.
- Licencia: los pesos, tokenizador y binario se liberan bajo Apache 2.0, pero la metodologia de entrenamiento, datasets, pesos maestros en precision completa, codigo de kernels internos y pruebas formales permanecen bajo propiedad intelectual privada, lo que limita la reproducibilidad completa del entrenamiento.
- Formato propietario: los pesos usan el formato .ouro6 y el unico runtime publicado es un CLI Linux x86-64 SSE2; no hay soporte para ecosistemas estandar (transformers, llama.cpp, vLLM), lo que dificulta la integracion en produccion.
- Estado research preview: no hay garantia de mantenimiento, soporte ni estabilidad de la API del binario.
- Sesgos conocidos: no se han publicado analisis de sesgos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Estebaneg/Ouroboros-v6.9-215M-Edge
- Portal cientifico: https://research.aft-ouroboros.org
- Sitio principal del proyecto: https://aft-ouroboros.org
- Licencia: https://huggingface.co/Estebaneg/Ouroboros-v6.9-215M-Edge/blob/main/LICENSE
