# ag-insights/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-hcq8-GGUF

## Resumen
Qwen3.8-Flash-Next GSQ-RCO Q2_0 (hyper-connections en q8_0) es un fichero GGUF derivado del modelo Qwen3.8-Flash-Next, quantizado por ISTA-DASLab con el metodo GSQ-RCO a Q2_0 y modifying posteriormente por ag-insights. El autor almacena las 194 matrices de hyper-connections como q8_0 en lugar de bf16; el resto de tensores es identico byte a byte al fichero original, de modo que carga en cualquier build de llama.cpp compatible con el original.

La motivacion es de rendimiento: las matrices de hyper-connections son pequenas pero se leen en cada token, y los kernels bf16 son lentos en GPUs NVIDIA antiguas. En Turing (RTX 2080 Ti 22 GB + T4 + RTX 4000, modelo repartido en tres tarjetas) se midio un +15,5 % de velocidad de decodificacion con draft DFlash2 y un +15,1 % sin draft, con una KLD media de 0,0082 y un 98,2 % de coincidencia en top token frente al original.

El modelo base presenta 176.943.899.520 parametros segun metadatos del Hub, y el repositorio ocupa 65,8 GB. Su licencia es Qwen Community License 1.0, con restricciones para uso comercial en servicios gestionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Qwen3.8-Flash-Next; el fichero es GGUF con quantizacion GSQ-RCO) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (en las mediciones se uso 2k y 26k de contexto) |
| Tipos de cuantizacion | GSQ-RCO Q2_0; matrices de hyper-connections en q8_0 (194 matrices); KV cache f16 en las pruebas |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other"/"qwen-community-license-1.0" en el Hub) |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento
El fichero original pertenece al modelo Qwen3.8-Flash-Next quantizado por ISTA-DASLab con su metodo GSQ-RCO a Q2_0; ag-insights no reentrena ni modifica los demas tensores, solo sustituye el tipo de dato de las 194 matrices de hyper-connections de bf16 a q8_0. La model card no detalla la arquitectura interna, los datos de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO o DPO; toda esa informacion remite al modelo base y al card de ISTA-DASLab, no disponible en la informacion proporcionada.

La innovacion tecnica del fichero es la re-cuantizacion selectiva de esas matrices a q8_0 para aprovechar kernels quantizados. Segun la model card, la misma modificacion la realizo antes WaveCut para NInfer-all (iramwavecut/ninfer-all PR #18, 9 de octubre de 2026) y pentacoxian-dev en un GGUF IQ3_XXS para el fork ds4 en Apple Silicon. Las pruebas de DFlash2 usaron un drafter Qwen3.8-Flash-Next-DFlash2 en Q8_0 con profundidad 2, y llama.cpp en version 1579b0254.

## Capacidades
- Generacion de texto conversacional: la etiqueta "conversational" aparece en el Hub; el pipeline no esta disponible.
- Inferencia con decodificacion especulativa: compatible con DFlash2 (drafter Qwen3.8-Flash-Next-DFlash2 en Q8_0, profundidad 2).
- Aceleracion en GPUs Turing: mejora de +15 % en decodificacion respecto al Q2_0 original en el entorno medido.
- Compatibilidad con llama.cpp: carga en cualquier build que ejecute el fichero original.
- Compatibilidad con endpoints: etiqueta "endpoints_compatible" en el Hub.
- Multilingue, tool calling, agentes, vision, audio y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Despliegue en GPUs Turing (RTX 2080 Ti, T4, RTX 4000): el fichero reduce el tiempo por llamada a los kernels de hyper-connections; en el reparto a tres tarjetas medido se obtienen 54,9 t/s con DFlash2 frente a 47,5 t/s del original.
- Servicio conversacional con llama.cpp: el fichero carga sin cambios de codigo en cualquier build que ya ejecute el Q2_0 original; se usaria como sustituto directo cuando la latencia en tarjetas antiguas sea el cuello de botella.
- Inferencia con contexto largo (26k) en servidores con poca VRAM: en las mediciones se uso contexto de 26k con KV cache f16 y DFlash2, con 54,9 t/s de decodificacion.
- Generacion especulativa con DFlash2: el modelo se integra como modelo objetivo con el drafter Qwen3.8-Flash-Next-DFlash2 en Q8_0, profundidad 2.
- Evaluacion de calidad de quantizaciones: el repositorio aporta KLD media de 0,0082 y 98,2 % de coincidencia en top token frente al original, util para decidir si el cambio q8_0 es aceptable en un pipeline concreto.
- Investigacion sobre quantizacion selectiva: reproduce la tecnica de la model card y permite compararla con el PR de WaveCut para NInfer-all y el GGUF IQ3_XXS de pentacoxian-dev.
- No se pueden documentar casos de tool calling, agentes, codigo, matematicas ni vision porque no hay informacion disponible en la model card.

## Benchmarks y rendimiento
Resultados medidos en la model card (RTX 2080 Ti 22 GB + Tesla T4 + Quadro RTX 4000, llama.cpp 1579b0254, KV cache f16, alternancia A B A B, ruido entre ejecuciones del 3 %):

| Metrica | Original Q2_0 | Este fichero | Cambio |
|---|---|---|---|
| Decode con draft DFlash2 (t/s) | 47,5 | 54,9 | +15,5 % |
| Decode sin draft (t/s) | 42,3 | 48,7 | +15,1 % |
| KLD media frente al original | - | 0,0082 | - |
| Coincidencia de top token | - | 98,2 % | - |
| Razon de perplejidad | - | 0,9999 | - |

Notas de la model card: KLD medida sobre 20 fragmentos de 512 tokens; en otro fichero del mismo modelo (un fine-tune con la misma quantizacion Q2_0) el mismo cambio dio +10 % con DFlash2 y +16 % sin DFlash2; en GPUs mas modernas la ganancia es menor (WaveCut reporta +4-6 % en una RTX 3090). No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 65,8 GB; para inferencia completa hay que sumar la KV cache en f16 y los buffers de llama.cpp. El reparto medido uso tres tarjetas de 22 GB, 16 GB y 8 GB aproximadamente (RTX 2080 Ti 22 GB, Tesla T4, Quadro RTX 4000).
- GPUs recomendadas segun la model card: RTX 2080 Ti 22 GB, Tesla T4 y Quadro RTX 4000 (Turing); se menciona tambien una RTX 3090 con ganancias de +4-6 %.
- Cabe en GPU de consumo? Si, la RTX 2080 Ti 22 GB es una tarjeta de consumo, en reparto con otras dos GPUs.
- Opciones de despliegue: llama.cpp (compatible con cualquier build que ejecute el original); no se menciona soporte de vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 54,9 t/s con draft DFlash2 y 48,7 t/s sin draft en el reparto de tres tarjetas citado.
- Drafters compatibles: Qwen3.8-Flash-Next-DFlash2 en Q8_0 con profundidad 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ag-insights/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-hcq8-GGUF (este fichero) | 176.943.899.520 | No disponible | 54,9 t/s con draft, 48,7 t/s sin draft (Turing, 3 GPUs) | qwen-community-license-1.0 | Hugging Face (0 descargas, 0 likes) |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (original) | Mismo modelo base | No disponible | 47,5 t/s con draft, 42,3 t/s sin draft (mismas pruebas) | qwen-community-license-1.0 | Hugging Face |
| NInfer-all (WaveCut, .ninfer) | No disponible | No disponible | Mencionado como el primero en aplicar el cambio (PR #18, 9 Oct 2026); sin cifras en la card | No disponible | Repositorio iamwavecut/ninfer-all |
| GGUF IQ3_XXS de pentacoxian-dev para fork ds4 | No disponible | No disponible | Aplico el mismo cambio en Apple Silicon; sin cifras en la card | No disponible | No disponible |

## Limitaciones y advertencias
- Es un fichero modificado: el autor advierte explicitamente de que no es identico al original y remite a NOTICE para ver que cambio.
- La quantizacion Q2_0 es muy agresiva; la KLD media de 0,0082 y el 98,2 % de coincidencia en top token implican una deriva minima pero medible respecto al original.
- Beneficio limitado en hardware moderno: en una RTX 3090 la ganancia baja a +4-6 %.
- Licencia: Qwen Community License 1.0; si se opera un Model-as-a-Service o un AI Work Assistant se necesita una licencia separada de Qwen antes del uso comercial; los productos por encima de 100 millones de usuarios mensuales o 20 millones de USD de ingresos mensuales deben mostrar el nombre del modelo. Es un resumen de la card, no asesoramiento legal.
- La model card no documenta idiomas, arquitectura, longitud de contexto oficial, sesgos ni riesgo de alucinacion; todos esos datos recaen en el modelo base y en el card de ISTA-DASLab.
- Los unicos terminos de uso comprobados en el Hub son los de la licencia; otras etiquetas del repo no especifican restricciones adicionales.
- Advertencia de produccion: el repositorio tiene 0 descargas y 0 likes, y las cifras de rendimiento son mediciones del autor sin verificacion externa en el Hub.

## Enlaces
- Fichero GGUF en Hugging Face: https://huggingface.co/ag-insights/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-hcq8-GGUF
- Modelo base (quantizacion ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- PR de WaveCut para NInfer-all (iamwavecut/ninfer-all PR #18): mencionado en la card; URL no disponible
- Licencia: fichero LICENSE en el repositorio del fichero GGUF
- Papers, blogs demo y builds: no disponibles en la informacion proporcionada
