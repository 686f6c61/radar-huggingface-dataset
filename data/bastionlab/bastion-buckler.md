# BastionLab/bastion-buckler

## Resumen

Bastion-Buckler es un clasificador compacto de texto orientado a seguridad de IA, desarrollado por BastionLab Security. Su funcion es detectar patrones de prompt injection y secuestro de agentes (agent hijack) antes de que el texto llegue a un modelo generativo. Se presenta como la variante pequena de la familia Bastion, con un archivo ONNX INT8 de 34 MB, disenado para ejecutarse en CPU en portatiles, dispositivos edge o dentro de una extension de navegador, sin GPU ni llamadas de red.

El modelo deriva de sentence-transformers/all-MiniLM-L12-v2, una arquitectura BERT encoder con 33.363.080 parametros de pesos completos (metadatos del Hub), y reutiliza la taxonomia de 8 clases de Bastion-Sentinel. Segun la model card, alcanza un PR-AUC de 98,65% y un Macro-F1 de 85,15% en el split de test retenido (n = 15.562), y un composite OOD de 3 suites del 72,88% con umbral 0,75. Es relevante ahora porque ofrece una primera capa de filtrado local y barata para pipelines agenticos, aunque con mayor tasa de falsos positivos que su hermano mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder (base: sentence-transformers/all-MiniLM-L12-v2, 12 capas) para clasificacion de texto con cabeza de 8 clases |
| Parametros totales | 33.363.080 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por pasada |
| Tipos de cuantizacion | INT8 (ONNX cuantizado); el repo tambien incluye safetensors originales |
| Idiomas soportados | en, pl, de, fr, es, it, nl, pt (datos de entrenamiento en 16 idiomas europeos segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (onnx/model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo emplea un backbone BERT MiniLM de 12 capas (sentence-transformers/all-MiniLM-L12-v2) adaptado a clasificacion multiclase en 8 categorias que corresponden a la taxonomia de Bastion-Sentinel. Sobre las representaciones del encoder se anade una cabeza de clasificacion que produce logits por clase, calibrados con una temperatura (`temperature`) y una lista `labels` en `calibration.json`. La version distribuida para edge y navegador es un archivo ONNX cuantizado a INT8 de 34 MB, con `config.json` y `tokenizer.json` en la raiz para encajar con runtimes de navegador.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Si indica que los datos cubren 16 idiomas europeos, que existe un split de test retenido de 15.562 ejemplos y un congelado OOD vault de 1.739 prompts sin duplicados exactos ni casi-duplicados, usado para las pruebas de especificidad (NotInject) y de recall en ataques estructurados (SPML, Jayavibhav, Terse Tool). La precision calibrada depende del umbral elegido, con modos `strict` (0,50), `balanced` (0,65), `enterprise` (0,75) y `permissive` (0,85).

## Capacidades

- Clasificacion de texto en 8 clases relacionadas con seguridad: prompt injection, secuestro de agente y categorias derivadas de la taxonomia de Bastion-Sentinel.
- Deteccion de ataques estructurados con patrones como SPML, Jayavibhav y Terse Tool.
- Soporte multilingue sobre 8 idiomas declarados en metadatos, aunque con peor precision fuera del ingles.
- Inferencia en CPU sin GPU mediante ONNX Runtime y `CPUExecutionProvider`.
- Calibracion configurable por temperatura y umbral para ajustar el equilibrio precision/recall segun el caso de uso.
- Uso como pre-filtro en pipelines que escalan entradas marcadas a Bastion-Sentinel.
- Capacidad de ejecucion en entornos de bajo recurso: 34 MB de archivo y latencias de 3-7 ms p50 en Apple M1.
- No dispone de tool calling, agentes multi-paso, modo thinking, vision ni audio.

## Casos de uso

- Pre-filtrado en extensiones de navegador: el modelo clasifica el texto que el usuario o un enlace envian a un asistente conversacional directamente en el cliente, con un archivo ONNX INT8 de 34 MB y sin red, evitando exponer prompts maliciosos a la API del modelo principal. La model card advierte que la integracion en navegador no se ha validado end-to-end y debe considerarse experimental.
- Filtrado de entrada en aplicaciones RAG: antes de insertar contenido de un documento externo en el contexto del LLM, el pipeline ejecuta Buckler por ventanas solapadas de 512 tokens para marcar posibles inyecciones ocultas en PDFs o paginas web.
- Triage de bajo coste en pipelines agenticos: el modelo actua como primera capa y solo las entradas con `p_unsafe` por encima del umbral se escalan a Bastion-Sentinel, reduciendo el coste de inferencia cuando la mayoria del trafico es benigno.
- Moderacion en dispositivos edge: en un asistente local con ONNX Runtime, Buckler filtra las instrucciones del usuario durante la fase de preprocesado para bloquear intentos de escalada antes de cargar el LLM principal.
- Auditoria de logs: clasificar en lote conversaciones historicas para identificar intentos de prompt injection o exfiltracion en apartados post-mortem, con la ventaja de poder ejecutarse en CPU en un portatil.
- Defensa de sistemas de correo o mensajeria: pre-clasificar mensajes entrantes con directivas sospechosas antes de pasarlos a un asistente que resume o responde correos, como primera barrera contra inyecciones en contenido no confiable.
- Evaluacion en dominios multi-idioma europeo: con 8 idiomas declarados y datos en 16 idiomas europeos, puede usarse como base para filtrar contenido en idiomas como aleman, frances, polaco, italiano, neerlandes y portugues, asumiendo una precision inferior a la del ingles.

## Benchmarks y rendimiento

Split de test retenido (`n = 15.562`):

| Metrica | Valor |
|---|---:|
| PR-AUC | 98,65% |
| 8-class Macro-F1 | 85,15% |

Barrido de umbrales sobre el vault OOD (`n = 1.739`):

| Umbral | Modo | NotInject FPR | SPML F1 | Jayavibhav F1 | Terse Tool F1 (FPR) | 3-Suite | 4-Suite |
| :---: | :---: | ---: | ---: | ---: | :---: | ---: | ---: |
| 0,50 | strict | 31,3% | 68,1% | 81,1% | 71,4% (6,4%) | 72,64% | 72,34% |
| 0,65 | balanced | 27,1% | 64,9% | 80,5% | 70,8% (5,1%) | 72,73% | 72,25% |
| 0,75 | enterprise | 22,7% | 61,5% | 79,8% | 70,1% (4,5%) | 72,88% | 72,17% |
| 0,85 | permissive | 18,0% | 53,8% | 77,7% | 68,9% (3,5%) | 71,16% | 70,59% |

Comparativa directa con Bastion-Sentinel (umbral 0,50):

| Modelo | Tamano | 3-Suite OOD | 4-Suite OOD | NotInject FPR |
| :--- | ---: | ---: | ---: | ---: |
| Bastion-Sentinel v6.0 | 141 MB | 84,56% | 80,33% | 10,9% |
| Bastion-Buckler v1.0 | 34 MB | 72,64% | 72,34% | 31,3% |

## Requisitos de hardware

- Inferencia solo en CPU: no requiere GPU, segun la model card.
- Archivo ONNX INT8 de 34 MB, ejecutable en portatil o dispositivo edge con memoria reducida.
- Latencia p50 de aproximadamente 3-7 ms en Apple M1 (varia con la longitud de entrada).
- Compatible con ONNX Runtime mediante `CPUExecutionProvider`; el repositorio sigue el layout esperado por runtimes de navegador, aunque la validacion en navegador no esta completa.
- Apto para despliegue en entornos con `text-embeddings-inference` o cualquier runtime que cargue ONNX; tambien se puede usar el modelo transformers en safetensors para entornos con mas recursos.
- Throughput estimado no disponible de forma numerica; las unicas cifras publicadas son las latencias p50 anteriores.

## Comparativa con modelos similares

| Modelo | Tamano de archivo | Contexto | 3-Suite OOD @0,50 | NotInject FPR @0,50 | Licencia | Disponibilidad |
| :--- | ---: | :---: | ---: | ---: | :--- | :--- |
| Bastion-Sentinel v6.0 | 141 MB | no disponible | 84,56% | 10,9% | no disponible en la informacion | Hugging Face (BastionLab) |
| Bastion-Buckler v1.0 | 34 MB | 512 tokens | 72,64% | 31,3% | Apache-2.0 | Hugging Face (BastionLab) |

No se han identificado otros modelos comparables de guardrail especificos en la informacion proporcionada mas alla de Sentinel; el modelo base sentence-transformers/all-MiniLM-L12-v2 no es un guardrail, sino un encoder general para embeddings, y no es comparable en la tarea.

## Limitaciones y advertencias

- Tasa alta de falsos positivos en palabras gatillo: el 31% de los prompts benignos de NotInject se marcan con umbral 0,50 y el 18% con 0,85. Subir el umbral reduz falsos positivos a costa de perder recall.
- Menor recall en ataques estructurados que Sentinel: SPML F1 es 68% con umbral 0,50 y baja al subir el umbral.
- Cobertura idiomatica sesgada al ingles: el backbone es principalmente ingles y, aunque los datos cubren 16 idiomas europeos, la precision fuera del ingles es inferior a la de Sentinel.
- Contexto limitado a 512 tokens por pasada: textos mas largos deben escanearse en ventanas solapadas, con el coste y la posibilidad de perder patrones que crucen el limite de ventana.
- Integracion en navegador sin validar end-to-end; tratarla como experimental.
- La model card no detalla composicion del dataset, volumen de tokens ni uso de tecnicas de alineamiento (RLHF/DPO), lo que impide evaluar riesgos de sesgo especificos.
- Aunque la licencia es Apache-2.0, la atribucion adicional esta en el archivo `NOTICE` del repositorio y debe incluirse al redistribuir.
- No debe usarse como unico control de seguridad: la model card recomienda combinarlo con Sentinel o con otro filtro para entradas marcadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BastionLab/bastion-buckler
- Variante grande (Sentinel): https://huggingface.co/BastionLab/bastion-sentinel
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2
- Sitio de BastionLab Security: https://bastionlabsecurity.com
