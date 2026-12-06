# jabuticaba-ai/jabuticaba-privacidade-4b

## Resumen

Jabuticaba Privacy 4B es un especialista en clasificacion de politicas de privacidad construido sobre el modelo base S5-nano de Maritaca AI. Dado un fragmento de texto y un requisito de transparencia (por ejemplo, si la politica indica con quien se comparten los datos personales), el modelo responde Yes/No en un unico forward pass, devolviendo ademas una probabilidad y un margen de decision. Esta disenado para verificar el cumplimiento de GDPR (en ingles) y LGPD (en portugues) en documentos de politica de privacidad.

El modelo implementa una arquitectura de doble sistema: un "System 1" rapido que emite decisiones tipadas mediante una cabeza de clasificacion (decision head), y un "System 2" generativo que se activa solo cuando el margen de la decision es bajo. Esta pensado para ejecutarse integramente en el navegador mediante WebGPU y la libreria s1s2, con pesos cuantizados a int4 y un peso de descarga de 2,44 GB.

Su relevancia actual radica en la combinacion de clasificacion estructurada de alta fidelidad (97,4 % de coincidencia con el modelo fp32 en el conjunto de desarrollo) con un despliegue ligero en cliente, orientado a auditoria de privacidad y analisis de cumplimiento normativo sin enviar documentos sensibles a servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en S5-nano (Maritaca AI) con capas GatedDeltaNet; cabeza de clasificacion (pointer head) sobre el modelo base |
| Parametros totales | 4B (segun nombre del modelo; no se detalla desglose en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (onnxruntime-genai 0.19); variantes fp32 y bf16 en los adaptadores PyTorch de referencia |
| Idiomas soportados | en, pt |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (onnxruntime-genai, int4); adaptador PyTorch y cabezas en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de S5-nano de Maritaca AI (licencia Apache-2.0) y anade una cabeza de clasificacion tipo pointer head entrenada con la receta de Kev. La innovacion principal es la separacion en dos sistemas: un System 1 que realiza una unica pasada forward para emitir una decision tipada (Yes/No) con probabilidad y margen, y un System 2 generativo que se invoca solo cuando el margen cae por debajo de un umbral calibrado sobre datos etiquetados propios. La escalada reutiliza el prefill del System 1 y conserva la respuesta tipada original.

El entrenamiento se realizo sobre tres fuentes de datos: GDPR-Transparency-200 (politicas GDPR en ingles, GPL-3.0), el corpus Claudinha (politicas LGPD en portugues, CC BY 4.0) y datos sinteticos Kev (legacy_policy, compositional). La variante "Kev-faithful" se entreno durante 2 epocas con la regla de learning rate de Kev y merge en fp32; existe una variante "joint" con 1 epoca y merge en bf16. No se especifica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion binaria de fragmentos de politica de privacidad frente a requisitos de transparencia (GDPR y LGPD), con salida tipada Yes/No (o Sim/Nao en portugues).
- Emision de probabilidad y margen de decision por cada respuesta, lo que permite umbralizar y priorizar revision humana.
- Modo System 2 generativo para justificar o citar la frase que evidencia la decision, activable solo en casos de bajo margen.
- Escalada condicional mediante umbral calibrado sobre datos propios (margin gate).
- Transferencia zero-shot a CCPA (ingles) sin entrenamiento especifico.
- Ejecucion en navegador con WebGPU mediante la libreria s1s2.
- Soporte de multiples preguntas por pasada (questions como array).
- Capacidades multilingues limitadas a ingles y portugues.

## Casos de uso

- Auditoria de politicas de privacidad: dado un documento GDPR o LGPD, el modelo evalua cada requisito de transparencia (por ejemplo, destinatarios de los datos, finalidades, plazos de conservacion) y emite decisiones Yes/No con probabilidad y margen, permitiendo generar un informe de cobertura por requisito.
- Revision previa a publicacion de politicas: integrado en un pipeline editorial, marca que secciones de una politica no abordan los requisitos exigidos antes de su publicacion, gracias a la clasificacion en una sola pasada.
- Triaje para equipos legales: el margen de decision permite enrutar automaticamente los casos de baja confianza a revision humana, reduciendo el volumen de documentos que un jurista debe revisar manualmente.
- Despliegue en cliente sin exposicion de datos: al ejecutarse en el navegador con WebGPU, permite analizar politicas de privacidad sensibles sin enviar el texto a un servidor, lo que encaja con requisitos de confidencialidad.
- Verificacion de proveedores: comprobar si las politicas de terceros (proveedores cloud, partners publicitarios) abordan los requisitos de transparencia exigidos por GDPR o LGPD antes de firmar un contrato.
- Analisis de transferencia normativa: usar el modelo para evaluar politicas CCPA en ingles de forma zero-shot (balanced accuracy 82,9 % en fp32) como aproximacion inicial, con revision posterior.
- Generacion de justificaciones citables: en los casos escalados al System 2, obtener la frase concreta que evidencia el cumplimiento, util para documentar auditorias.

## Benchmarks y rendimiento

Resultados de balanced accuracy de la cabeza pointer. Conjunto de test held-out con pesos fp32 PyTorch de la variante Kev-faithful:

| Conjunto | Balanced accuracy (%) |
|---|---|
| GDPR (ingles), n = 558 | 89,4 |
| LGPD (portugues), n = 802 | 83,4 |
| CCPA (ingles, zero-shot), n = 420 | 82,9 |

Build int4 medido en navegador (Chrome WebGPU, Mac M2 Pro), preliminar, split de desarrollo:

| Conjunto | Balanced accuracy (%) | Decisiones distintas vs fp32 (%) |
|---|---|---|
| GDPR | 90,4 | 3,1 |
| LGPD | 87,3 | 2,2 |
| CCPA | 82,4 | 2,6 |

Build int4 "joint" medido en navegador (test held-out):

| Conjunto | Balanced accuracy (%) |
|---|---|
| GDPR | 87,8 |
| LGPD | 80,8 |
| CCPA | 81,9 |

Fidelidad del build int4 frente al modelo fp32 PyTorch: misma decision en el 97,4 % de 1.112 preguntas de desarrollo (intervalo de confianza del 95 %: 96,3 a 98,2), tanto con lectura de cabeza como de logits.

## Requisitos de hardware

- Descarga del build int4: 2,44 GB (ONNX onnxruntime-genai 0.19).
- Requiere WebGPU; no hay kernel de CPU para las capas GatedDeltaNet, por lo que no puede ejecutarse en CPU.
- Validado en navegador Chrome con WebGPU sobre Apple M2 Pro.
- No se especifican requisitos de VRAM para GPU dedicadas ni modelos concretos de GPU recomendados.
- Opciones de despliegue: navegador via libreria s1s2 (github.com/eduardoworrel/s1s2) y onnxruntime-genai; los adaptadores PyTorch y cabezas estan en el repositorio eduardoworrel/S5-nano-GDPR-LGPD-LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencias del mismo ecosistema se pueden citar:

| Modelo | Relacion | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| maritaca-ai/S5-nano | Modelo base | no disponible | Apache-2.0 | Hugging Face |
| eduardoworrel/S5-nano-GDPR-LGPD-ONNX-genai-int4-S1S2 | Misma build publicada por otro autor | 4B (segun nombre) | GPL-3.0 | Hugging Face |
| eduardoworrel/S5-nano-GDPR-LGPD-LoRA | Adaptador y cabezas PyTorch | 4B (segun nombre) | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo indica si un fragmento aborda un requisito, no si una politica cumple la normativa; no constituye asesoramiento legal.
- Entrenado sobre politicas GDPR (ingles) y LGPD (portugues); CCPA nunca se entreno y solo funciona por transferencia zero-shot.
- La cabeza solo funciona con las palabras de opcion exactas con las que fue entrenada ("Yes"/"No" en ingles, "Sim"/"Nao" en portugues); traducciones u otras variantes cambian el prompt y no funcionan.
- Solo soporta WebGPU; no hay kernel de CPU para las capas GatedDeltaNet.
- Los resultados del build int4 en navegador son preliminares y medidos en un unico dispositivo (Mac M2 Pro, Chrome).
- Riesgo de alucinacion en el modo System 2 generativo al citar frases; la decision tipada se conserva pero la justificacion debe verificarse.
- Licencia GPL-3.0 por los datos de entrenamiento GDPR-Transparency-200, lo que impone restricciones de copyleft para uso comercial y redistribucion.
- No se especifican sesgos conocidos, longitud de contexto ni composicion detallada del dataset de entrenamiento.
- El umbral de escalada debe calibrarse sobre datos etiquetados propios; no viene preajustado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jabuticaba-ai/jabuticaba-privacidade-4b
- Build alternativa: https://huggingface.co/eduardoworrel/S5-nano-GDPR-LGPD-ONNX-genai-int4-S1S2
- Adaptador PyTorch y cabezas: https://huggingface.co/eduardoworrel/S5-nano-GDPR-LGPD-LoRA
- Modelo base S5-nano: https://huggingface.co/maritaca-ai/S5-nano
- Libreria s1s2: https://github.com/eduardoworrel/s1s2
- Paper Browser Immune System: https://arxiv.org/abs/2611.15302
- Dataset GDPR-Transparency-200: https://github.com/tomcory/privacy-policy-annotator
- Corpus Claudinha: https://zenodo.org/records/13371639
- Receta Kev: https://github.com/jaredpalmer/kev
- Precursor alias3-web: https://huggingface.co/aliasrobotics/alias3-web
