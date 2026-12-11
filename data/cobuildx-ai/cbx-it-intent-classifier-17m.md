# CobuildX-AI/cbx-it-intent-classifier-17M

## Resumen

cbx-it-intent-classifier-17M es un clasificador de texto en ingles especializado en detectar la intencion de tickets de service desk de TI. Lo desarrolla CobuildX-AI y se distribuye bajo licencia Apache-2.0. Resuelve un problema muy concreto: enrutar automaticamente tickets de helpdesk hacia una de 50 intenciones de TI (por ejemplo `PASSWORD_RESET`, `VPN_ISSUE`, `SOFTWARE_INSTALL` o `PHISHING_REPORT`), incluyendo dos categorias de escape: `OUT_OF_SCOPE` para peticiones que no son de TI e `INSUFFICIENT_INFORMATION` para tickets sin peticion clara.

El modelo es un fine-tune del encoder Ettin de 17M parametros (jhu-clsp/ettin-encoder-17m), una arquitectura de tipo ModernBERT, con 16.876.082 parametros totales. Su ventana de entrada es de 1.024 tokens (unas 750 palabras). La propuesta de valor es el coste y la latencia: segun el autor, procesa un ticket en aproximadamente 1,5 ms en CPU de portatil, lo que lo hace apto para clasificacion en linea de alto volumen sin coste por llamada.

Es relevante ahora por la tendencia a sustituir APIs de clasificacion remotas por modelos pequenos desplegados localmente en pipelines de ITSM. El autor publica una comparativa frente a un modelo de decision por API (Jev) y frente a un enfoque zero-shot (GLiClass), y ofrece tambien una variante de 68M parametros. La version actual es v0.1 y puede fijarse con `revision="v0.1"`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo ModernBERT (base: Ettin encoder 17M) |
| Parametros totales | 16.876.082 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (entrada; texto mas largo se trunca) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor evalua en fp16 en GPU) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte del encoder Ettin de 17M parametros, una arquitectura de tipo ModernBERT orientada a eficiencia en CPU y contextos moderados. Sobre esa base se ha realizado un fine-tune de clasificacion supervisada para 50 clases de intencion de TI agrupadas en diez familias (identidad y acceso, software, hardware, red, comunicacion, datos e infraestructura, seguridad, ciclo de vida del empleado y otros).

Los datos de entrenamiento son 30.000 tickets sinteticos de service desk de TI escritos por CobuildX para este modelo, 600 por intencion, con variedad de longitudes (desde una linea hasta hilos largos con firmas y errores pegados) y de estilos (formal, telegrafico, con erratas, ingles no nativo, estilo chat). No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un fine-tune supervisado convencional. El autor indica que el modelo se entreno sin label smoothing, lo que explica que la confianza de la clase top sea a menudo cercana a 1,0 incluso en respuestas incorrectas.

## Capacidades

- Clasificacion de intencion de tickets de TI en 50 clases predefinidas, con descripcion de una linea y familia por intencion (definidas en `intent_config.json`).
- Deteccion de peticiones fuera de alcance (`OUT_OF_SCOPE`) y de tickets sin informacion suficiente (`INSUFFICIENT_INFORMATION`).
- Salida con la intencion, su descripcion, su familia, una puntuacion de confianza y el top 3 de intenciones.
- Procesamiento de texto de ticket (asunto y/o cuerpo) de hasta 1.024 tokens, con truncado del exceso.
- Inferencia local de muy baja latencia en CPU, apta para clasificacion en linea.
- Compatibilidad con `transformers` pipeline de `text-classification` y con text-embeddings-inference / endpoints compatibles.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento automatico de tickets de helpdesk: cada ticket entrante se clasifica en una de las 50 intenciones y se asigna al grupo de resolucion correspondiente, aprovechando la latencia de aproximadamente 1,5 ms por ticket en CPU para procesar colas completas en tiempo real.
- Triaje de seguridad: deteccion de `PHISHING_REPORT`, `MALWARE_REPORT` y `SECURITY_INCIDENT_REPORT` para escalar de inmediato al equipo de seguridad, con la ventaja de que el modelo corre en local y el contenido sensible del ticket no sale de la infraestructura.
- Filtrado previo a un LLM mayor: usar el clasificador como primera etapa para descartar `OUT_OF_SCOPE` e `INSUFFICIENT_INFORMATION` y reservar modelos generativos caros solo para los tickets que requieren respuesta redactada.
- Analitica y etiquetado retrospectivo: clasificar grandes volumenes de tickets historicos para construir dashboards de demanda por familia de intencion y detectar picos (por ejemplo, aumentos de `VPN_ISSUE` o `WIFI_ISSUE`).
- Automatizacion de auto-servicio: enrutar intenciones como `PASSWORD_RESET` o `MFA_SETUP` a flujos de autogestion sin intervencion humana, usando el top 3 de intenciones para ofrecer opciones al usuario.
- Clasificacion en el borde o en entornos con restricciones: al ser un modelo de 17M con licencia Apache-2.0 y pesos safetensors, puede desplegarse en contenedores pequenos o en portatiles de agentes sin dependencia de APIs externas ni coste por llamada.
- Preetiquetado para anotacion humana: generar etiquetas candidatas con confianza y top 3 para que los anotadores solo revisen los casos dudosos, acelerando la construccion de un dataset propio.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre su benchmark de 3.000 tickets en ingles (60 por intencion), separado del entrenamiento:

| Modelo | Accuracy | Macro F1 | Latencia por ticket (CPU) | Latencia por ticket (GPU) |
|---|---|---|---|---|
| Jev (API de modelo de decision), zero-shot | 90,6% | 0,903 | 289 ms (API remota) | no aplica (API remota) |
| cbx-it-intent-classifier-68M | 88,0% | 0,877 | 7,6 ms | 10,7 ms |
| cbx-it-intent-classifier-17M (este modelo) | 81,2% | 0,808 | 1,5 ms | 4,9 ms |
| GLiClass large v1.0, zero-shot | 56,3% | 0,558 | 270 ms | 25,9 ms |

Notas de la evaluacion segun el autor: CPU Apple M4 (4 hilos) y GPU NVIDIA TITAN RTX (modelos CBX en fp16); latencia mediana de 3 ejecuciones sobre las mismas 1.000 tickets del benchmark, incluyendo tokenizacion. En el split sintetico de test (3.000 tickets retenidos de la distribucion de entrenamiento) el modelo alcanza 92,0% de accuracy y macro F1 de 0,920.

El autor senala que la mayor parte de la brecha frente a Jev se concentra en pares de intenciones relacionadas: `DEVICE_REPLACEMENT` frente a `HARDWARE_FAILURE`, `ACCOUNT_CREATE` frente a `EMPLOYEE_ONBOARDING`, `EMPLOYEE_OFFBOARDING` frente a `ACCESS_REVOKE`, y `MFA_SETUP` / `SOFTWARE_LICENSE` frente a `IT_INFORMATION_REQUEST`.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 16,9M parametros; en fp32 ocupa aproximadamente 68 MB de pesos y en fp16 unos 34 MB, por lo que la VRAM necesaria es minima (del orden de cientos de MB incluyendo activaciones y overhead del runtime).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor evalua en una NVIDIA TITAN RTX. No requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU de portatil; el autor reporta 1,5 ms por ticket en CPU Apple M4 con 4 hilos.
- Opciones de despliegue: `transformers` pipeline, text-embeddings-inference y endpoints compatibles; el autor incluye un wrapper propio (`cbx_intent`) y un `example.py`.
- Latencia y throughput: 1,5 ms por ticket en CPU y 4,9 ms en GPU (TITAN RTX, fp16) segun el autor; el throughput agregado depende del batching y del runtime, y no se publica una cifra concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-it-intent-classifier-17M | 16,9M | 1.024 tokens | 81,2% | Apache-2.0 | Hugging Face (local) |
| cbx-it-intent-classifier-68M | no disponible | no disponible | 88,0% | no disponible en la informacion | Hugging Face (local) |
| Jev (TypeSafe System One) | no disponible (API) | no disponible | 90,6% | no disponible (servicio) | API remota |
| GLiClass large v1.0 | no disponible | no disponible | 56,3% | no disponible en la informacion | Hugging Face (zero-shot) |

La comparativa se limita a los modelos incluidos en la evaluacion del autor; no se dispone de datos de otros clasificadores de intencion de TI para contrastar.

## Limitaciones y advertencias

- Datos de entrenamiento completamente sinteticos: el texto real de tickets, los nombres de sistemas internos y la jerga de cada empresa pueden diferir; el autor recomienda probar con tickets propios antes de confiar en el modelo.
- Una sola intencion por ticket: si un ticket contiene dos peticiones, el modelo devuelve solo la principal.
- Calibracion deficiente: al entrenarse sin label smoothing, la confianza top suele estar cerca de 1,0 incluso en respuestas incorrectas; cualquier umbral de revision o derivacion manual debe calibrarse con tickets propios.
- Solo ingles: no cubre tickets en castellano ni en otros idiomas.
- Ventana de 1.024 tokens: los tickets mas largos se truncan, lo que puede perder informacion relevante en hilos extensos.
- Rendimiento inferior al de la API Jev en el benchmark del autor (81,2% frente a 90,6%), con confusiones concentradas en pares de intenciones relacionadas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con alta confianza.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al ser datos sinteticos, la distribucion de estilos puede no reflejar la de un helpdesk real.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Ettin y de cualquier dependencia del wrapper `cbx_intent`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-it-intent-classifier-17M
- Variante de 68M: https://huggingface.co/CobuildX-AI/cbx-it-intent-classifier-68M
- Modelo base Ettin encoder 17M: https://huggingface.co/jhu-clsp/ettin-encoder-17m
