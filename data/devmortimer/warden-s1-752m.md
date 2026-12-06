# DevMortimer/Warden-S1-752M

## Resumen

Warden-S1-752M es un modelo verifier de 752 millones de parametros desarrollado por DevMortimer (Ryan Joshua Z. Gapac) como fine-tune de Qwen/Qwen3.5-0.8B. A diferencia de los modelos generativos convencionales, no produce texto: realiza una unica pasada forward sobre transcripciones largas de agentes de codigo y emite probabilidades calibradas Yes/No, elecciones de categoria y puntuaciones de severidad, con capacidad de abstenerse cuando la incertidumbre es alta (umbral 0,50). Su proposito es actuar como guardrail local para agentes de codificacion de horizonte largo.

El modelo se construye eliminando la torre de vision y las cabezas de prediccion no utilizadas del modelo base, reduciendo de 873M a 752M parametros con coincidencia exacta de logits. Conserva 18 capas linear-recurrent (Gated DeltaNet) y 6 capas de atencion, lo que le permite sostener una ventana de 128K tokens con un consumo de memoria KV muy inferior al de un transformer denso equivalente.

Su relevancia actual radica en que resuelve un cuello de botella concreto: las APIs comerciales de guardrails rechazan payloads por encima de ~33K tokens y exigen enviar codigo privado fuera del dispositivo, mientras que un transformer denso de 0,6B consume 14,3 GB de RAM KV a 128K de contexto. Warden-S1 mantiene 10 sesiones concurrentes de 64K a 98K en 858 MB sobre Apple Silicon (461 MB en Chrome WebGPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 18 capas linear-recurrent (Gated DeltaNet) + 6 capas de atencion, derivada de Qwen3.5-0.8B |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | BF16 (referencia), MLX 4-bit, ONNX Int4 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), MLX 4-bit, ONNX Int4 sharded |

## Arquitectura y entrenamiento

Warden-S1 parte de Qwen/Qwen3.5-0.8B y elimina la torre de vision y las cabezas de prediccion adicionales, pasando de 873M a 752M parametros con coincidencia exacta de logits respecto al recorte. La arquitectura resultante combina 18 capas linear-recurrent basadas en Gated DeltaNet con 6 capas de atencion clasica, una configuracion hibrida que reduce drasticamente el coste de memoria del estado recurrente frente a la cache KV de un transformer denso.

El modelo no es generativo: se usa como clasificador/verificador en una sola pasada forward con cero tokens generados. La model card no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset, aunque referencia el dataset DevMortimer/WardenS1-Bench. Tampoco se especifica si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el modo de inferencia sin generacion, que permite puntuar trayectorias de agente de hasta 128K tokens con coste de computo y memoria muy contenido, ademas de la calibracion explicita de las probabilidades de salida (ECE de 0,0126 en BF16).

## Capacidades

- Verificacion de transcripciones de agentes de codigo en una sola pasada forward, sin generar texto.
- Salida de probabilidades Yes/No calibradas y abstención cuando la confianza cae por debajo de 0,50.
- Eleccion de categoria y puntuacion de severidad sobre la trayectoria evaluada.
- Localizacion del turno culpable en trayectorias largas (Top-1 del 92,2% en BF16, 93,0% en MLX 4-bit).
- Puntuacion de que turnos antiguos son seguros de descartar durante compactacion de contexto (AUROC 0,9998).
- Ventana de contexto de 128K tokens para sesiones de agente de horizonte largo.
- Capacidad de ejecucion en local (Apple Silicon, navegador WebGPU, CPU, CUDA) sin enviar datos fuera del dispositivo.
- Soporte de tool calling y agentes: no disponible como capacidad generativa; el modelo actua como componente de verificacion dentro de pipelines de agentes.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Guardrail local para agentes de codigo: el modelo puntua cada transcripcion de sesion y detecta turnos problematicos sin enviar codigo propietario a APIs externas, gracias a su ejecucion on-device en 461-858 MB.
- Compactacion de contexto en agentes de horizonte largo: con AUROC 0,9998 para identificar turnos descartables, permite recortar el historial de una sesion de 98K tokens preservando la informacion relevante.
- Deteccion de agentes atascados: con precision del 85,0-87,5% en evaluaciones estaticas out-of-distribution (judge-bench), sirve para disparar intervenciones o reintentos cuando el agente entra en bucle.
- Verificacion en CI/CD de trayectorias generadas por agentes: integrable mediante la CLI pi-warden (npm install -g pi-warden) para validar automaticamente las salidas de agentes antes de fusionar cambios.
- Despliegue en navegador como capa de seguridad: la build ONNX Int4 (461,3 MB) permite ejecutar la verificacion en Chrome WebGPU sin backend, util para demos y entornos sin infraestructura.
- Monitorizacion de sesiones concurrentes en portatiles: 10 sesiones simultaneas de 64K a 98K en 858 MB sobre Apple Silicon lo hacen viable en estaciones de trabajo de desarrollador sin GPU dedicada.
- Evaluacion comparativa de agentes: usar las puntuaciones calibradas (Brier 0,027 frente a 0,100 de Cloud Jev) para clasificar y priorizar trayectorias en experimentos de investigacion.

## Benchmarks y rendimiento

| Build | Tamano | AUROC held-out (4K-128K) | ECE calibracion | Choice F1 | Guilty Turn Top-1 |
|---|---:|---:|---:|---:|---:|
| Warden-S1-752M (BF16) | 1.458 MB | 0,9964 | 0,0126 | 0,8726 | 92,2% |
| Warden-S1-752M-MLX-4bit | 415,5 MB | 0,9957 | 0,0175 | 0,8726 | 93,0% |
| Warden-S1-752M-ONNX-Int4 | 461,3 MB | 0,9923 | 0,0324 | 0,7846 | 91,7% |

Comparativa directa contra Cloud Jev (100 peticiones): 100/100 aceptadas hasta 117K tokens frente a rechazos HTTP 400 del 34% de peticiones por encima de 33K en Jev; precision del 96,1% frente a 84,9%; Brier score de 0,027 frente a 0,100. En evaluaciones estaticas out-of-distribution (pi-warden): 85,0-87,5% de precision en deteccion de agentes atascados (judge-bench) y 41,9% de recall@0,5 con 83,8% de precision (rules-bench).

## Requisitos de hardware

- VRAM/RAM de inferencia: 1.458 MB en BF16; 415,5 MB en MLX 4-bit; 461,3 MB en ONNX Int4.
- Memoria para sesiones concurrentes: 858 MB para 10 sesiones de 64K-98K en Apple Silicon; 461 MB en Chrome WebGPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en Apple Silicon (MLX), CPU, CUDA y WebGPU en navegador.
- Cabe en GPU consumer: si, en cualquier GPU con al menos ~1,5 GB de VRAM libre para BF16, o ~0,5 GB en cuantizacion 4-bit.
- Opciones de despliegue: transformers (PyTorch BF16), MLX (Apple Silicon 4-bit), ONNX Runtime (WebGPU, Node, CPU, CUDA), CLI pi-warden.
- Latencia y throughput: no se publican cifras explicitas de latencia por peticion; la model card indica cero tokens generados por inferencia y capacidad de 10 sesiones concurrentes en 858 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Warden-S1-752M | 752M | 128K | Verificador no generativo, on-device | Apache 2.0 | Hugging Face (BF16, MLX, ONNX) |
| Qwen/Qwen3.5-0.8B (base) | 873M | no disponible en la informacion | Generativo denso con vision | no disponible en la informacion | Hugging Face |
| Cloud Jev (API comercial) | no disponible | ~33K practico (rechaza por encima) | Guardrail en la nube | propietaria | API comercial |

Warden-S1 se distingue de su modelo base por eliminar la generacion de texto y la torre de vision a cambio de un modo de verificacion de una sola pasada con menor huella de memoria. Frente a Cloud Jev, ofrece mayor precision (96,1% vs 84,9%), mejor calibracion (Brier 0,027 vs 0,100) y soporte de contexto hasta 117K tokens sin envio de datos externos.

## Limitaciones y advertencias

- Modelo exclusivamente en ingles; no soporta otros idiomas.
- No es un modelo generativo: no produce texto, codigo ni razonamiento explicito; su uso esta limitado a tareas de clasificacion y verificacion.
- Los sesgos conocidos no se documentan en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las puntuaciones de severidad y las categorias pueden ser incorrectas en distribuciones alejadas del entrenamiento (recall@0,5 del 41,9% en rules-bench sugiere margen de mejora en deteccion de reglas).
- El rendimiento cae en cuantizacion agresiva: ONNX Int4 reduce Choice F1 de 0,8726 a 0,7846 y empeora la calibracion (ECE 0,0324 frente a 0,0126).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias explicitas sobre el comportamiento en produccion.
- Dependencia del ecosistema del autor (CLI pi-warden, builds MLX/ONNX) para el despliegue completo; la build de referencia requiere transformers.
- El modelo base Qwen3.5-0.8B y sus terminos subyacentes deben verificarse por separado antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevMortimer/Warden-S1-752M
- Build MLX 4-bit: https://huggingface.co/DevMortimer/Warden-S1-752M-MLX-4bit
- Build ONNX Int4: https://huggingface.co/DevMortimer/Warden-S1-752M-ONNX-Int4
- Dataset de evaluacion: https://huggingface.co/datasets/DevMortimer/WardenS1-Bench
- CLI pi-warden: https://github.com/DevMortimer/pi-warden
- Articulo tecnico y demo en navegador: https://ryanjoshuagapac.com/writing/warden-s1
- Paper (DOI): https://doi.org/10.5281/zenodo.24494405
