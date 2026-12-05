# DevMortimer/Warden-S1-752M-MLX-4bit

## Resumen

Warden-S1-752M-MLX-4bit es la variante cuantizada a 4 bits para Apple Silicon (formato MLX) de Warden-S1-752M, un modelo pequeno de 752 millones de parametros desarrollado por DevMortimer (Ryan Joshua Z. Gapac) como verificador local de "sistema 1" para agentes de codigo de horizonte largo. A diferencia de los modelos generativos convencionales, no produce texto: recibe una transcripcion completa de un agente de codificacion y la puntua en un unico forward pass (cero tokens generados), devolviendo probabilidades calibradas Si/No, elecciones de categoria y puntuaciones de severidad, con abstención a 0,50 cuando no esta seguro.

El modelo se construye a partir de Qwen/Qwen3.5-0.8B eliminando la torre de vision y las cabezas de prediccion no utilizadas (de 873M a 752M parametros, con coincidencia exacta de logits), lo que deja una arquitectura hibrida de 18 capas lineales-recurrentes mas 6 capas de atencion, con una ventana de contexto de 128K tokens. Esta combinacion de contexto largo y bajo coste de memoria KV es precisamente lo que permite mantener 10 sesiones concurrentes de 64K a 98K tokens en 858 MB sobre Apple Silicon (o 461 MB en Chrome WebGPU), frente a los 14,3 GB de RAM KV que consumiria un transformer denso estandar de 0,6B a 128K de contexto.

Su relevancia actual radica en que las APIs comerciales de guardrails rechazan cargas superiores a unos 33K tokens y obligan a enviar codigo privado fuera del dispositivo. Warden-S1 ofrece una alternativa local que, segun la model card, supera al servicio comercial Cloud Jev en precision (96,1% frente a 84,9%) en una comparativa de 100 peticiones, aceptando el 100% de las solicitudes hasta 117K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (18 capas lineales-recurrentes + 6 capas de atencion), derivado de Qwen3.5-0.8B |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | 4 bits (MLX); existe tambien BF16 y ONNX-Int4 en otros repositorios |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); repo de 0,5 GB; pesos 4-bit de 415,5 MB |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido heredado de Qwen3.5-0.8B, compuesto por 18 capas lineales-recurrentes y 6 capas de atencion. El autor obtuvo el modelo eliminando la torre de vision y las cabezas de prediccion adicionales del modelo base, pasando de 873M a 752M parametros con coincidencia exacta de logits respecto al original. Esta mezcla de capas recurrentes y de atencion reduce de forma drastica el coste de memoria de la cache KV en contextos largos, lo que constituye la innovacion tecnica central: permite sostener ventanas de 128K tokens con una huella de memoria muy inferior a la de un transformer denso equivalente.

El modelo no es generativo: se emplea como clasificador y verificador en un unico forward pass, con salidas calibradas (probabilidades Si/No, elecciones de categoria y puntuaciones de severidad). La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; unicamente referencia el dataset de evaluacion DevMortimer/WardenS1-Bench. Los datos de calibracion y rendimiento publicados corresponden a evaluaciones held-out entre 4K y 128K tokens.

## Capacidades

- Clasificacion y verificacion de transcripciones de agentes de codigo en un solo forward pass, sin generar texto.
- Salida de probabilidades calibradas Si/No, elecciones de categoria y puntuaciones de severidad.
- Abstención explicita cuando la confianza es inferior a 0,50.
- Localizacion de la "turno culpable" en trayectorias largas (Top-1 del 93,0% en la variante MLX 4-bit).
- Puntuacion de que turnos antiguos son seguros de descartar durante la compactacion de contexto (AUROC de 0,9998).
- Soporte de contexto largo de hasta 128K tokens con coste de memoria KV reducido.
- Capacidad de ejecucion local en Apple Silicon mediante MLX y en navegador mediante WebGPU (variante ONNX).
- Capacidad de ejecucion concurrente: 10 sesiones de 64K a 98K tokens en 858 MB.
- No soporta generacion de texto, tool calling, agentes multi-paso ni vision (la torre de vision fue eliminada).
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Guardrail local para agentes de codigo: el modelo recibe la transcripcion completa de una sesion de agente y devuelve una probabilidad calibrada de que la trayectoria sea correcta, permitiendo bloquear o revisar acciones antes de aplicarlas, sin enviar codigo privado a la nube.
- Deteccion de agentes atascados: con una precision del 85,0% al 87,5% en evaluaciones estaticas fuera de distribucion (judge-bench), puede integrarse en un bucle de control que detecte cuando un agente de codigo repite pasos sin avanzar.
- Compactacion de contexto en sesiones largas: la puntuacion AUROC de 0,9998 sobre que turnos antiguos son seguros de descartar permite eliminar historial redundante sin perder informacion critica, reduciendo el coste de contexto en agentes de horizonte largo.
- Localizacion de errores en trayectorias: con un Top-1 del 93,0% identificando el turno culpable, sirve para generar informes de depuracion que senalan exactamente que paso de una sesion de agente introdujo el fallo.
- Despliegue en estaciones de trabajo Apple Silicon: al ocupar 415,5 MB en 4 bits y permitir 10 sesiones concurrentes en 858 MB, es viable como servicio local permanente en un Mac sin GPU dedicada.
- Verificacion en navegador: la variante ONNX-Int4 (461,3 MB) permite ejecutar el verificador en Chrome WebGPU, habilitando entornos de desarrollo web donde el codigo no puede salir del navegador.
- Evaluacion automatizada de pipelines de agentes: integrado en CI/CD, puede puntuar transcripciones generadas por agentes en pruebas de regresion y detectar degradaciones de comportamiento entre versiones.

## Benchmarks y rendimiento

| Build | Tamano | AUROC held-out (4K-128K) | ECE de calibracion | F1 de eleccion | Top-1 turno culpable |
|---|---:|---:|---:|---:|---:|
| Warden-S1-752M (BF16) | 1.458 MB | 0,9964 | 0,0126 | 0,8726 | 92,2% |
| Warden-S1-752M-MLX-4bit (Apple Silicon) | 415,5 MB | 0,9957 | 0,0175 | 0,8726 | 93,0% |
| Warden-S1-752M-ONNX-Int4 (navegador/CPU/CUDA) | 461,3 MB | 0,9923 | 0,0324 | 0,7846 | 91,7% |

- Comparativa de 100 peticiones frente a Cloud Jev: 100/100 aceptadas hasta 117K tokens (Jev devolvio HTTP 400 en el 34% de las peticiones por encima de 33K), precision del 96,1% frente al 84,9%, y Brier score de 0,027 frente a 0,100.
- Evaluaciones estaticas fuera de distribucion con pi-warden: precision del 85,0% al 87,5% en deteccion de agentes atascados (judge-bench) y recall@0,5 del 41,9% con precision del 83,8% (rules-bench).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 415,5 MB para los pesos en 4 bits; 858 MB para 10 sesiones concurrentes de 64K a 98K tokens en Apple Silicon.
- GPU recomendadas: Apple Silicon (M-series) mediante MLX; la variante ONNX-Int4 funciona en CUDA, CPU y Chrome WebGPU.
- Cabe en cualquier GPU de consumo y en equipos Apple Silicon de gama de entrada, dado el reducido tamano de pesos y la baja huella de cache KV.
- Opciones de despliegue: MLX para Apple Silicon, ONNX Runtime para navegador/CPU/CUDA, y la CLI pi-warden (`npm install -g pi-warden`) como guardrail para agentes de codigo.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica que la inferencia es de un unico forward pass con cero tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Warden-S1-752M-MLX-4bit | 752M | 128K | Verificador no generativo, 4-bit MLX | Apache 2.0 | Hugging Face (108 descargas) |
| Qwen3.5-0.8B (modelo base) | 873M | No disponible | Modelo generativo multimodal | No disponible | Hugging Face |
| Cloud Jev (servicio comercial) | No disponible | Rechaza cargas superiores a ~33K | Guardrail en la nube | Comercial | API en la nube |
| Transformer denso de 0,6B | ~600M | 128K | Generativo denso | Variable | Variable |

La comparativa directa con Cloud Jev en la model card muestra una precision del 96,1% frente al 84,9% y un Brier score de 0,027 frente a 0,100. Frente a un transformer denso de 0,6B, la ventaja declarada es de memoria KV: 858 MB para 10 sesiones frente a 14,3 GB a 128K de contexto.

## Limitaciones y advertencias

- Modelo exclusivamente en ingles; no soporta otros idiomas.
- No es generativo: no produce texto, codigo ni razonamiento explicito, por lo que no puede sustituir a un LLM convencional.
- La torre de vision fue eliminada, por lo que no procesa imagenes.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si existe riesgo de clasificacion erronea en trayectorias fuera de distribucion: el recall@0,5 cae al 41,9% en rules-bench.
- La calibracion se degrada ligeramente en la cuantizacion 4-bit (ECE de 0,0175 frente a 0,0126 en BF16), lo que puede afectar al umbral de abstención de 0,50.
- La licencia Apache 2.0 permite uso comercial, pero la model card no detalla condiciones adicionales ni responsabilidades del autor.
- Los datos de benchmarks proceden del propio autor y del dataset WardenS1-Bench; no se han verificado de forma independiente en la informacion disponible.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni latencia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/DevMortimer/Warden-S1-752M-MLX-4bit
- Modelo base PyTorch BF16: https://huggingface.co/DevMortimer/Warden-S1-752M
- Variante ONNX-Int4: https://huggingface.co/DevMortimer/Warden-S1-752M-ONNX-Int4
- Dataset de evaluacion: https://huggingface.co/datasets/DevMortimer/WardenS1-Bench
- Articulo tecnico: https://ryanjoshuagapac.com/writing/warden-s1
- Paper (DOI): https://doi.org/10.5281/zenodo.24494405
- CLI pi-warden: https://github.com/DevMortimer/pi-warden
