# Chargezen/Chargezen-FinePrint-Trap-4B-GGUF

## Resumen

Chargezen-FinePrint-Trap-4B-GGUF es un modelo de 4.205.751.296 parametros derivado de Qwen/Qwen3.5-4B y ajustado mediante LoRA de rango 24 para auditar clausulas contractuales comerciales en ingles. Lo publica Chargezen bajo licencia Apache 2.0 y se distribuye en formato GGUF (cuantizaciones Q4_K_M y Q8_0), lo que permite ejecutarlo con Ollama o llama.cpp en un puesto de trabajo local sin enviar borradores confidenciales a servicios en la nube.

El modelo resuelve un fallo concreto de los modelos base: la mala interpretacion de ventanas de preaviso expresadas con palabras o meses de calendario ("three calendar months" = 90 dias) y la descalibracion al decidir si una clausula de renovacion automatica ("evergreen") o un suelo de precios exige una redline estandar o una escalada dura. La solucion combina un gancho determinista de hechos contractuales (`[COMPUTED_CONTRACT_FACTS]`) con el postentrenamiento LoRA, y produce salida JSON estructurada con los campos `trap_class`, `action` y `notice_days`.

Sobre el conjunto de test disjunto de 60 clausulas de FinePrintTrapBench-2027, la exactitud multifield pasa del 40,00% del base sin adaptar al 81,67% con la combinacion de LoRA y hechos precomputados (McNemar exacto p = 2.236e-05). Es relevante ahora porque demuestra, con numeros reproducibles, que la aritmetica determinista y la adaptacion ligera de pesos atacan modos de fallo distintos sin necesidad de un modelo mayor ni de infraestructura GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-4B) con adaptador LoRA fusionado, rango 24 |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (2,55 GiB) y Q8_0 (4,17 GiB) en GGUF |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`; conversiones desde pesos MLX/Hugging Face) |

## Arquitectura y entrenamiento

La base es Qwen/Qwen3.5-4B, un transformer decoder-only de 4,2 mil millones de parametros. Sobre el se aplico un ajuste LoRA de rango 24 durante 100 iteraciones de masked-prompt fine-tuning sobre 480 clausulas de entrenamiento, con 60 clausulas adicionales disjuntas como conjunto de test. La perdida de validacion bajo de 1,0980 a 0,0950 (-91,35%) en 3,31 minutos de entrenamiento en un Apple M5 Pro, con un pico de memoria Metal de 6,36 GB.

El componente diferencial es el gancho determinista `[COMPUTED_CONTRACT_FACTS]`, que inyecta en el prompt la aritmetica exacta de dias de preaviso y las fechas limite de renovacion calculadas fuera del modelo. La ablacion de tres brazos separa el efecto: el modelo base sin adaptar sobre texto bruto obtiene 40,00% de exactitud; anadir solo el gancho de hechos sube al 51,67% (Arm B); y el LoRA postentrenado sobre el mismo gancho alcanza 81,67% (Arm C), con una diferencia entre B y C significativa (McNemar p = 2.935e-03) y un intervalo de confianza bootstrap al 95% de [+25,00%, +58,33%] frente al base. La validez de esquema JSON es del 100,00% en los tres brazos.

Para la conversion a GGUF se saneo el peso de las 81 tensores RMSNorm (desplazamiento de -1,0) y se transpusieron 24 tensores conv1d a la disposicion de Hugging Face antes de ejecutar `convert_hf_to_gguf.py` y `llama-quantize`, con verificacion posterior mediante `llama-simple` sobre conocimiento general ("Paris") y emision de JSON de dominio.

Datos de entrenamiento: clausulas reales de contratos comerciales provenientes de CUAD v1 (The Atticus Project, licencia CC-BY-4.0, contratos originales de presentaciones publicas de la U.S. SEC EDGAR) y de TeraflopAI/SEC-EDGAR (Apache 2.0 / dominio publico federal de EE. UU.), concretamente parrafos de Form 10-K Exhibit 10 y compromisos comerciales. No se informa de RLHF, DPO ni otros procesos de alineacion adicionales.

## Capacidades

- Generacion de texto en ingles orientada a dominio legal y de contratacion comercial.
- Clasificacion de trampas contractuales (`trap_class`) y seleccion calibrada de la accion de redline (`action`: redline estandar frente a escalada dura).
- Calculo asistido de ventanas de preaviso (`notice_days`) a partir de expresiones en palabras o meses de calendario en el texto de la clausula.
- Emision de JSON estructurado con validez de esquema del 100,00% en el conjunto de test.
- Deteccion de clausulas de renovacion automatica ("evergreen") y de techos o suelos de precio en el ambito de la clausula.
- Soporte de tool calling / function calling: no disponible segun la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta orientado a la auditoria de una clausula aislada por invocacion.
- Capacidades multilingues: no; solo ingles.
- Capacidad especial: consumo del prefijo determinista `[COMPUTED_CONTRACT_FACTS]` que debe calcularse fuera del modelo antes de la inferencia.

## Casos de uso

- Triage de contratos en un departamento de compras: el modelo procesa clausulas comerciales de 130 a 740 caracteres y devuelve un JSON con la clase de trampa y la accion recomendada, lo que permite enrutar automaticamente las clausulas de riesgo alto a revision humana.
- Revision de renovaciones automaticas: a partir del campo `notice_days` y de los hechos precomputados de fecha limite, se puede generar un calendario de alertas para evitar renovaciones tacitas en acuerdos "evergreen".
- Auditoria de techos y suelos de precio: el modelo emite `null` en `max_price_increase_pct` cuando el techo no existe o es ilimitado, lo que evita falsos positivos en clausulas de indexacion sin limite en el texto injerido.
- Control de riesgo en la carga de contratos en un workflow interno: al ejecutarse localmente con Ollama o llama.cpp sobre GGUF Q4_K_M, ningún borrador sale de la red corporativa, requisito habitual en contratacion bajo confidencialidad.
- Preprocesado para un motor de extraccion a mayor escala: la salida JSON valida al 100% se puede usar como entrada estructurada en un pipeline de extraccion posterior o en una base de datos de obligaciones contractuales.
- Filtrado previo en una herramienta de edicion asistida: las clausulas cuyo `action` se marque como escalada dura se bloquean de la reescritura automatica y se derivan a asesoria juridica, mientras las marcadas como redline estandar siguen a revision humana con propuesta de cambio.
- Integracion en un gate de pre-seleccion de clausulas: el modelo se complementa con el detector ONNX Chargezen-FinePrint-12M-ONNX (7,888 ms en INT8) para descartar rapidamente clausulas sin riesgo y reservar el 4B para las candidatas.

## Benchmarks y rendimiento

Ablacion de tres brazos sobre el split de test disjunto de FinePrintTrapBench-2027 (n = 60 clausulas, temp = 0,0):

| Brazo | Esquema JSON valido | Exactitud multifield exacta (`trap_class` + `action` + `notice_days`) | Ganancia vs. Arm A (IC bootstrap 95%) | McNemar exacto p vs. Arm C |
|---|---:|---:|---:|---:|
| Arm A: Qwen3.5-4B sin adaptar (clausula bruta) | 100,00% | 40,00% | baseline | 2.236e-05 |
| Arm B: Qwen3.5-4B sin adaptar + `[COMPUTED_CONTRACT_FACTS]` | 100,00% | 51,67% | +11,67% | 2.935e-03 |
| Arm C: LoRA postentrenado + `[COMPUTED_CONTRACT_FACTS]` | 100,00% | 81,67% | +41,67% ([+25,00%, +58,33%]) | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks generales en la informacion disponible. Si se informa de una comprobacion cualitativa de retencion de conocimiento general mediante `llama-simple` ("Paris" verificado como correcto), sin puntuacion numerica de suite.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB con Q4_K_M y 4,2 GB con Q8_0, mas el espacio de contexto KV, que no se detalla en la informacion disponible.
- GPU recomendadas: no se especifican modelos concretos en la model card. El entrenamiento de referencia se ejecuto en un Apple M5 Pro con 6,36 GB de pico de memoria Metal, lo que indica que la inferencia es viable en Apple Silicon.
- Cabe en GPU de consumo: si, con las reservas de contexto habituales, dado que Q4_K_M ocupa 2,55 GiB y Q8_0 4,17 GiB. No se aportan cifras de rendimiento por GPU concreta.
- Opciones de despliegue: Ollama y llama.cpp de forma nativa; tambien se puede servir a traves de endpoints compatibles con el Hub, segun la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponible para el modelo 4B. El componente complementario ONNX de 12M se cita con 7,888 ms en INT8, como referencia separable.

## Comparativa con modelos similares

No se han facilitado datos comparativos con modelos de la misma categoria en la informacion disponible. Como referencia interna, la propia model card aporta la comparacion dentro de la familia derivada de Qwen3.5-4B (base sin adaptar, base con gancho de hechos y modelo postentrenado), que se resume a continuacion:

| Modelo | Parametros | Contexto | Exactitud multifield (test n = 60) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-FinePrint-Trap-4B-GGUF (Arm C) | 4.205.751.296 | no disponible | 81,67% | Apache 2.0 | GGUF en el Hub |
| Qwen3.5-4B sin adaptar + hechos (Arm B) | 4.205.751.296 | no disponible | 51,67% | Apache 2.0 (heredada del base) | pesos base en el Hub de Qwen |
| Qwen3.5-4B sin adaptar, texto bruto (Arm A) | 4.205.751.296 | no disponible | 40,00% | Apache 2.0 | pesos base en el Hub de Qwen |

## Limitaciones y advertencias

- Alcance restringido a clausulas comerciales aisladas en ingles de 130 a 740 caracteres; el modelo no razona sobre acuerdos completos que distribuyan definiciones, anclas de renovacion y tarifas entre distintos anexos.
- Devuelve `null` en `max_price_increase_pct` cuando el techo no aparece o es ilimitado; no infiere techos presentes en otros anexos ni en documentos separados.
- Solo ingles: no hay soporte multilingue declarado.
- No es asesoramiento legal ni sustituto de la revision de un profesional habilitado; la model card lo describe expresamente como asistente de triage de compras.
- Precision del 81,67% en exactitud multifield deja un margen sustancial de error; los campos `trap_class`, `action` y `notice_days` deben validarse contra el contrato real antes de cualquier accion.
- La exactitud depende de que el gancho `[COMPUTED_CONTRACT_FACTS]` se calcule correctamente fuera del modelo; con texto bruto sin precomputar, el rendimiento cae en torno a 40-52% segun el brazo.
- Riesgo de alucinacion en condiciones fuera de distribucion: aunque el esquema JSON se valida al 100% en el test, la validez de forma no garantiza la correccion del contenido.
- Sesgos derivados del corpus: los contratos de CUAD y de presentaciones 10-K de la U.S. SEC EDGAR proceden del marco contractual estadounidense, por lo que los umbrales de accion se calibraron para practica de EE. UU. y pueden no ajustarse a otras jurisdicciones.
- Las clausulas originales de CUAD estan bajo CC-BY-4.0 y la atribucion a The Atticus Project (Hendrycks et al., 2021) es obligatoria al redistribuir productos derivados del conjunto; la responsabilidad sobre el uso de los contratos subyacentes recae en el usuario, segun el descargo de The Atticus Project.
- Licencia del modelo: Apache 2.0; no se declaran restricciones comerciales adicionales, pero conviene verificar la licencia del modelo base Qwen3.5-4B por si impone terminos propios.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-FinePrint-Trap-4B-GGUF
- Conjunto de datos de evaluacion: https://huggingface.co/datasets/Chargezen/FinePrintTrapBench-2027
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Detector ONNX complementario: https://huggingface.co/Chargezen/Chargezen-FinePrint-12M-ONNX
- Demo de navegador (deteccion de trampas de renovacion automatica): https://huggingface.co/spaces/Chargezen/FinePrint-AutoRenewal-Trap-Detector
- Dataset CUAD v1: https://huggingface.co/datasets/theatticusproject/cuad-qa
- Articulo CUAD (Hendrycks et al., 2021): https://arxiv.org/abs/2103.06268
- The Atticus Project: https://www.atticusprojectai.org/cuad
- Aviso legal de The Atticus Project: https://www.atticusprojectai.org/disclaimer
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset SEC EDGAR: https://huggingface.co/datasets/TeraflopAI/SEC-EDGAR
