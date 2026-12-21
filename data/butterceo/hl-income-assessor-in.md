# butterceo/hl-income-assessor-in

## Resumen

Home-Loan Income Assessor (India) es un adaptador LoRA de bajo rango entrenado sobre Qwen3.5-2B, un modelo base de 2.000 millones de parametros, orientado a evaluar la elegibilidad de prestamos hipotecarios en la India. Lo publica el usuario butterceo en Hugging Face dentro del marco del Adaptive Intelligence Challenge y utiliza la plataforma Adaption para la adaptacion de datos y el ajuste fino supervisado. El adaptador ocupa aproximadamente 0,1 GB en el repositorio y se distribuye con licencia MIT.

El modelo resuelve un problema muy concreto: dado un perfil de prestatario (asalariado, autonomo, profesional con ITR o comerciante con GST), selecciona el metodo de calculo de ingresos segun el denominado Open Rulebook v1, calcula la renta mensual tasada, aplica el ratio FOIR (Fixed Obligation to Income Ratio) y el LTV (Loan-to-Value) y devuelve el importe de prestamo elegible junto con el desglose del calculo. Su relevancia practica radica en que el modelo base no conoce ni las reglas ni el formato de salida, mientras que el adaptador alcanza un 98,3 % de acierto en metodo y decision sobre 60 casos de evaluacion reservados.

La arquitectura subyacente es la del transformer Qwen3.5-2B, sobre el que se aplica un adaptador LoRA con rango 32 y alpha 64. El contexto y el resto de parametros tecnicos del modelo base no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-2B) con adaptador LoRA (r=32, alpha=64, dropout 0.05) |
| Parametros totales | Modelo base de 2.000 millones; tamano del adaptador no disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (r=32, alpha=64, dropout 0,05) montado sobre Qwen3.5-2B. El ajuste se realizo mediante supervisacion de instrucciones (SFT) durante 3 epocas y 75 pasos, con una tasa de aprendizaje maxima de 1,5e-4, utilizando Adaption AutoScientist (Tiny). La configuracion del adaptador hace referencia a `togethercomputer/Qwen3.5-2B`, aunque la evaluacion publicada se ejecuto con `Qwen/Qwen3.5-2B`.

Los datos de entrenamiento consisten en 500 filas del rulebook generadas sinteticamente mediante un script (`generate.py`) con semillas fijas, a las que Adaption anadio 500 filas de proposito general para alcanzar el minimo de 1.000 filas de la plataforma. No se emplearon datos reales de clientes ni de entidades financieras. La perdida de entrenamiento evoluciono de 1,40 a 0,57 y la de validacion de 0,75 a 0,74. Durante la inspeccion previa al entrenamiento se detecto que las completions mejoradas por Adaption alteraban margenes, valores de FOIR y el formato de salida, por lo que se opto por entrenar con las completions originales. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Evaluacion de elegibilidad hipotecaria segun el Open Rulebook v1: seleccion del metodo de ingresos (salarial, GROSS_RECEIPTS, NET_PROFIT, GST_SURROGATE o NOT_ASSESSABLE).
- Calculo de la renta mensual tasada, redondeada a la baja a multiplos de 100 rupias.
- Aplicacion de la tabla FOIR (50 %, 55 % o 60 % segun tramos de renta) y calculo de la capacidad de EMI restando las cuotas existentes.
- Determinacion de la tenure maxima segun edad y tipo de prestatario (60 anos para asalariados, 70 para autonomos) y rechazo si es inferior a 5 anos.
- Calculo del LTV maximo segun el valor de la propiedad (90 %, 80 % o 75 %) y seleccion de la restriccion vinculante.
- Generacion de la salida con el desglose completo del calculo en un formato de lineas fijas.
- Capacidad de razonamiento aritmetico sencillo dentro del dominio del rulebook.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Pre-evaluacion de solicitudes hipotecarias: el modelo clasifica el metodo de ingresos aplicable y emite una decision preliminar (ELIGIBLE, NOT_ELIGIBLE o NOT_ASSESSABLE) con el desglose del calculo, lo que permite filtrar solicitudes antes de la revision humana.
- Explicacion auditable de decisiones de credito: la salida incluye linea a linea el metodo, la renta tasada, el FOIR, la capacidad de EMI, la tenure, el LTV y la restriccion vinculante, lo que facilita la trazabilidad ante auditorias o reclamaciones.
- Generacion de casos de prueba para sistemas de scoring: los 500 casos sinteticos y las 60 evaluaciones reservadas pueden servir como conjunto de referencia para validar motores de reglas o modelos de credito.
- Formacion y simulacion de analistas: el modelo puede utilizarse en entornos de practica para mostrar como se aplica un rulebook de prestamos hipotecarios en el mercado indio.
- Integracion en asistentes de atencion al prestatario: el modelo puede responder consultas sobre que documentacion o metodo de ingresos necesita un solicitante segun su perfil.
- Prototipado de politicas de credito: al estar el rulebook codificado en el adaptador, permite experimentar con variantes de politica modificando el conjunto de entrenamiento y comparando decisiones.
- Clasificacion previa de perfiles para enrutamiento: el modelo puede etiquetar solicitudes por metodo de ingresos (NET_PROFIT, GST_SURROGATE, etc.) para asignarlas a equipos o flujos de revision especializados.

## Benchmarks y rendimiento

Evaluacion sobre 60 casos reservados (`eval.csv`), nunca vistos en entrenamiento, con el mismo prompt para ambos modelos y sin instrucciones adicionales:

| Campo | Base (Qwen3.5-2B) | Adaptado |
|---|---|---|
| Metodo | 0/60 (0 %) | 59/60 (98,3 %) |
| Decision | 0/60 (0 %) | 59/60 (98,3 %) |
| Restriccion vinculante | 0/50 (0 %) | 44/50 (88,0 %) |
| FOIR | 0/54 (0 %) | 44/54 (81,5 %) |
| Tenure | 0/51 (0 %) | 42/51 (82,4 %) |
| LTV | 0/50 (0 %) | 40/50 (80,0 %) |
| Renta tasada (dentro del 2 %) | 0/54 (0 %) | 42/54 (77,8 %) |
| Prestamo elegible (dentro del 2 %) | 0/50 (0 %) | 20/50 (40,0 %) |
| Todos los campos correctos | 0/60 (0 %) | 17/60 (28,3 %) |

Notas de lectura publicadas por el autor: el modelo base obtiene cero porque desconoce el rulebook y el formato de salida; el adaptado acierta metodo y decision en 59 de 60 casos; el punto debil es el importe final del prestamo (40 %), que depende de un calculo de valor presente que un modelo de 2B solo aproxima. La metrica AutoScientist win rate de Adaption fue de 26 para el modelo base y 74 para el adaptado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al tratarse de un adaptador sobre un modelo de 2.000 millones de parametros, el requisito vendra determinado por el modelo base y la cuantizacion elegida.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la libreria declarada es PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| butterceo/hl-income-assessor-in | Base 2B + LoRA | No disponible | 98,3 % metodo/decision; 40 % importe | MIT | Hugging Face, Kaggle, GitHub |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0 % en todos los campos | No disponible | Hugging Face |
| Alternativas de evaluacion crediticia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada otros modelos comparables especificos para evaluacion de prestamos hipotecarios en la India.

## Limitaciones y advertencias

- El importe final del prestamo solo es correcto en el 40 % de los casos; el autor recomienda usar el modelo para metodo, renta y decision, y recalcular el importe en codigo.
- Solo el 28,3 % de los casos tiene todos los campos correctos, por lo que no es apto como sistema autonomo de decision crediticia.
- El rulebook v1 es ilustrativo y generico; no corresponde a la politica de credito de ninguna entidad financiera real.
- Los datos de entrenamiento son 100 % sinteticos (500 casos generados con semillas fijas), lo que limita la generalizacion a perfiles reales fuera de la distribucion del generador.
- El modelo solo soporta ingles y esta especializado en el mercado indio; no se documenta comportamiento en otros idiomas ni en otras jurisdicciones.
- Riesgo de alucinacion en calculos aritmeticos complejos, especialmente en el valor presente del prestamo.
- Sesgos conocidos: no se documentan.
- La licencia MIT permite uso comercial, pero la ausencia de validacion con datos reales desaconseja su uso en produccion sin revision humana.
- El adaptador depende del modelo base Qwen3.5-2B; la configuracion cita `togethercomputer/Qwen3.5-2B` mientras que la evaluacion uso `Qwen/Qwen3.5-2B`, lo que puede introducir discrepancias.
- No se documentan requisitos de hardware, cuantizacion ni opciones de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/butterceo/hl-income-assessor-in
- GitHub (codigo, datos, rulebook y script de scoring): https://github.com/butter-ceo/hl-income-assessor-in
- Kaggle: https://www.kaggle.com/models/butterceo/hl-income-assessor-in
