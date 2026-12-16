# LuckyStep/Swift-Qwen4-35B-A3B-INT6-DenseINT8-QEngine

## Resumen

Swift-Qwen4-35B-A3B-INT6-DenseINT8-QEngine es un checkpoint cuantizado del fine-tune Swift-Qwen4-35B-A3B, a su vez derivado de Qwen/Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos por token. Lo publica el usuario LuckyStep y su proposito es ofrecer una version lista para ejecutar en QEngine, el motor de inferencia para el que fue convertido, con la receta de cuantizacion A-INT6 (INT6-DenseINT8) del autor de dicho motor.

El modelo hereda del fine-tune Swift su orientacion a eficiencia de tokens: reduce el "overthinking" (razonamiento redundante) manteniendo o mejorando las puntuaciones de benchmark, con reducciones de tokens de salida de entre el 25 % y el 48 % en ocho benchmarks segun la model card del modelo fuente. Ademas, al ser un derivado de Qwen4, mantiene capacidades multimodales (pipeline image-text-to-text) con torre de vision incluida.

Su relevancia practica es acotada pero clara: es un checkpoint especializado para QEngine 1.7.3 o superior, con cuantizacion mixta (expertos enrutados en INT6, capas densas y expertos compartidos en INT8) que reduce el error de cuantizacion a aproximadamente la mitad del de las variantes INT4, y con un drafter especulativo DFlash2 opcional que acelera la decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con Gated DeltaNet en proyecciones; arquitectura Qwen4) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT6 (expertos enrutados, GPTQ, escala fp16 por grupo de 128); INT8 (experto compartido, claves/valores de embedding por capa, capas densas); MTP head en formato original; rtn-int4 para la capa MTP re-cuantizada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de QEngine (no compatible con llama.cpp, vLLM ni otros motores) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. La model card menciona explicitamente proyecciones Gated DeltaNet dentro de las capas densas, lo que indica un diseno hibrido con mecanismos de atencion lineal o recurrentes junto a la atencion estandar. Incluye una torre de vision (activada solo con `--vision 1`) y una cabeza MTP (multi-token prediction) para decodificacion especulativa.

Sobre ese base, ukisai publico el fine-tune Swift, orientado a eficiencia de tokens: segun la model card, reduce el numero medio de tokens generados entre un 25,5 % y un 48,2 % en ocho benchmarks, mejorando en siete de ellos (Terminal-Bench 2.1, DeepSWE v1.1, GPQA-Diamond, C-Eval, IFBench, AIME 2026, LiveCodeBench) y con una ligera bajada en MMLU-Pro. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La cuantizacion se realizo con `qengine-convert r6.1` en modo `fast` con reutilizacion de deltas: los tensores no modificados por el fine-tune conservan los bytes cuantizados del checkpoint oficial A-INT6 de bpx03, y solo los tensores alterados por Swift se re-cuantizan. La fidelidad medida por el autor de QEngine sobre el modelo base es de KL de siguiente token frente a BF16 de aproximadamente 0,041 y una concordancia top-1 del 92 %; la fidelidad de esta version Swift no se ha medido por separado. Ademas se incluye en `dflash2/` un drafter de bloques DFlash2 (RadixArk/Qwen4-35B-A3B-Dflash2) que QEngine carga automaticamente y que puede redactar hasta 7 tokens por paso de decodificacion frente a los 2 de la cabeza MTP, con hasta un +28 % en codigo, matematicas y texto con contexto repetido; el motor mide la velocidad por conversacion y vuelve a la cabeza MTP cuando esta es mas rapida, y la verificacion no cambia, por lo que el drafter afecta solo a la velocidad y no a la distribucion de salida.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" con etiquetas think, heredado de Qwen4.
- Razonamiento matematico avanzado (AIME 2026: 95,33 % en el fine-tune Swift).
- Generacion y resolucion de codigo (LiveCodeBench: 72,16 %).
- Capacidades de agente y tareas de terminal (Terminal-Bench 2.1: 77,12 %; DeepSWE v1.1: 53,39 %).
- Seguimiento de instrucciones (IFBench: 44,60 %).
- Capacidades multimodales de imagen a texto mediante la torre de vision incluida, activable con `--vision 1`.
- Razonamiento cientifico (GPQA-Diamond: 87,17 %).
- Soporte multilingue parcial: C-Eval (92,20 %) indica competencia en chino; los idiomas exactos no estan disponibles.
- Decodificacion especulativa acelerada mediante la cabeza MTP y el drafter DFlash2 opcional.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Agentes de terminal y automatizacion de tareas de sistema: con un 77,12 % en Terminal-Bench 2.1 y reduccion del 48,2 % de tokens, el modelo es adecuado para agentes que ejecutan comandos y editan ficheros en bucles largos, donde el ahorro de tokens se traduce directamente en menor coste y latencia.
- Asistencia de programacion en produccion: el 72,16 % en LiveCodeBench y el 53,39 % en DeepSWE v1.1 lo hacen util para generacion y revision de codigo en pipelines de CI/CD, con el drafter DFlash2 aportando hasta un +28 % de velocidad en tareas de codigo.
- Razonamiento matematico y cientifico de alto nivel: el 95,33 % en AIME 2026 y el 87,17 % en GPQA-Diamond permiten usarlo como componente de resolucion de problemas en herramientas educativas o de analisis tecnico.
- Analisis de imagenes y documentos con texto: la torre de vision incluida (pipeline image-text-to-text) permite extraer informacion de capturas, diagramas o documentos escaneados en flujos de atencion al cliente o de procesamiento de facturas.
- Atencion al cliente automatizada en entornos con GPU de consumo: al ejecutarse en dos tarjetas de 24 GB (o una con aproximadamente un 40 % mas de latencia), es viable en despliegues on-premise modestos para conversaciones multi-turno con razonamiento.
- Evaluacion de cuantizacion y motores de inferencia: como checkpoint de referencia de la receta A-INT6 con KL de 0,041 frente a BF16, sirve para comparar fidelidad y velocidad de QEngine frente a otras alternativas de cuantizacion.
- Generacion de texto en chino e ingles: el 92,20 % en C-Eval respalda su uso en aplicaciones bilingues, aunque la lista completa de idiomas no esta documentada.

## Benchmarks y rendimiento

Los datos disponibles corresponden al fine-tune Swift sobre el modelo base Qwen4-35B-A3B, no a esta version cuantizada de forma independiente:

| Benchmark | Base | Swift | Variacion de tokens |
|---|---|---|---|
| Terminal-Bench 2.1 | 70,11 % | 77,12 % | -48,2 % |
| DeepSWE v1.1 | 52,21 % | 53,39 % | -25,5 % |
| GPQA-Diamond | 87,07 % | 87,17 % | -26,0 % |
| MMLU-Pro | 84,91 % | 84,48 % | -32,9 % |
| C-Eval | 91,77 % | 92,20 % | -27,9 % |
| IFBench | 43,80 % | 44,60 % | -38,5 % |
| AIME 2026 | 94,00 % | 95,33 % | -30,6 % |
| LiveCodeBench | 65,03 % | 72,16 % | -40,5 % |

Fidelidad de la cuantizacion A-INT6 medida sobre el modelo base por el autor de QEngine: KL de siguiente token frente a BF16 de aproximadamente 0,041 y concordancia top-1 del 92 %. El impacto de la cuantizacion sobre los benchmarks anteriores no se ha medido de forma separada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint esta disenado para ejecutarse en dos GPU de 24 GB; con una sola tarjeta de 24 GB funciona aproximadamente un 40 % mas lento, segun la model card.
- GPU recomendadas: GeForce RTX serie 3000, 4000 y 5000, en Linux y Windows.
- Compatibilidad con GPU de consumo: si, en tarjetas de 24 GB (por ejemplo RTX 3090, 4090 o 5090); con dos tarjetas se obtiene el rendimiento de referencia.
- Opciones de despliegue: exclusivamente QEngine 1.7.3 o superior mediante `server/run.sh 8080 --model <ruta>`; no carga en llama.cpp, vLLM ni otros motores.
- Latencia y throughput: no disponibles de forma numerica; la model card solo indica que el drafter DFlash2 puede aportar hasta un +28 % en codigo, matematicas y contexto repetido, y que una sola tarjeta es aproximadamente un 40 % mas lenta que dos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-INT6-DenseINT8-QEngine (este) | 35B totales / 3B activos | no disponible | Ver tabla de benchmarks del fine-tune Swift | Apache 2.0 | Solo QEngine |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Benchmarks Swift (BF16) | Apache 2.0 | Pesos BF16, formatos estandar |
| bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine | 35B totales / 3B activos | no disponible | Base Qwen4 cuantizado A-INT6; KL 0,041 frente a BF16 | Apache 2.0 | Solo QEngine |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Base de la familia | Apache 2.0 | Formatos estandar |

La diferencia clave frente al checkpoint oficial A-INT6 es el fine-tune Swift, que reduce tokens de salida entre el 25,5 % y el 48,2 %; frente al Swift en BF16, esta version ocupa menos VRAM a costa de la cuantizacion y de la dependencia exclusiva de QEngine.

## Limitaciones y advertencias

- Bloqueo de motor: el formato de pesos es propio de QEngine y no carga en llama.cpp, vLLM ni otros motores; requiere QEngine 1.7.3 o superior.
- Fidelidad no medida: la fidelidad de esta version cuantizada del fine-tune Swift no se ha medido por separado; las cifras de KL y top-1 corresponden al modelo base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje, agravado por la cuantizacion INT6 en los expertos enrutados; no hay evaluaciones especificas de alucinacion en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.
- Idiomas: la lista de idiomas soportados no esta disponible; solo hay evidencia indirecta de competencia en chino (C-Eval) e ingles.
- Dependencia del drafter: el drafter DFlash2 se carga automaticamente si esta presente y puede desactivarse con `FLASH_DFLASH=0`; afecta solo a la velocidad, no a la distribucion de salida.
- Licencia: Apache 2.0 heredada del modelo fuente, permisiva para uso comercial, pero sujeta a las condiciones de la licencia del modelo base Qwen4.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar despliegues que dependan de ventanas largas.
- Popularidad nula: el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/LuckyStep/Swift-Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Modelo fuente (fine-tune Swift): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plantilla de cuantizacion A-INT6: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Repositorio de QEngine: https://github.com/bpx03/QEngine
- Documentacion de Windows para QEngine: https://github.com/bpx03/QEngine/blob/main/docs/windows.md
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
