# karwin7664/VX-Llama-3.3-70B-Instruct-Uncensored-VTQ

## Resumen
VX-Llama-3.3-70B-Instruct-Uncensored-VTQ es una distribucion cuantizada en formato GGUF del modelo Llama-3.3-70B-Instruct en su variante "abliterated" (sin las capas de rechazo del ajuste por RLHF), publicada por el usuario karwin7664 bajo la libreria de inferencia VoltaXceed-Dense (`vxd`). Deriva directamente de `huihui-ai/Llama-3.3-70B-Instruct-abliterated`, un derivado de Llama-3.3-70B-Instruct de Meta al que se ha aplicado la tecnica de "abliteration" para eliminar la negativa a responder. La publicacion proporciona pesos ya cuantizados con el esquema propietario VTQ 1.0 (quantizer calibration-free de vectores/lattice), listos para ejecutarse en los motores CUDAXceed / VoltaXceed-Dense sobre GPUs NVIDIA desde Volta (sm_70) hasta Blackwell (sm_121a).

El interes practico de esta ficha reside en tres puntos: la cuantizacion VTQ permite cargar un modelo denso de 70B en una unica GPU de 32 GB (variante T3, 26,63 GiB) o en 48/80 GB (variante T4, 33,89 GiB), el repo incluye un drafter de decodificacion especulativa (`unsloth/Llama-3.2-1B-Instruct` cuantizado en VTQ_T4, 615 MiB) y el autor aporta benchmarks verificados en hardware V100. La licencia es `llama3.3`, la de Meta Llama 3.3, con las restricciones habituales de la Llama Community License.

El modelo esta pensado para despliegues que necesitan un LLM de 70B con generacion sin restricciones tematicas y ejecucion en VRAM reducida mediante cuantizacion de baja precision, a costa de soporte limitado fuera del ecosistema CUDAXceed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.3), cuantizacion nativa VTQ |
| Parametros totales | 70B (heredados de Llama-3.3-70B-Instruct, no verificados por recuento de parametros del repo) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible explicitamente en la informacion; el modelo base Llama-3.3-70B-Instruct soporta 128K tokens |
| Tipos de cuantizacion | VTQ_T3 (FFN) + VTQ_T3P5 (atención) + VTQ_T4 (cabeza); VTQ_T4 uniforme (~4,13 bpw, SQNR 22,3 dB); VTQ_T4 para el drafter de 1B |
| Idiomas soportados | no disponibles declarados en la ficha; el autor verifica generacion coherente en ingles y coreano (EN + KO) |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | GGUF (v3) con cuantizacion VTQ; tamano total del repo 65,6 GB |

Artefactos incluidos en el repositorio:

| Fichero | Formato / precision | Tamano | GPU recomendada |
|---|---|---|---|
| `llama3_3_70b_instruct_uncensored_vtq_t3.gguf` | VTQ_T3 FFN + VTQ_T3P5 Attn + VTQ_T4 Head | 26,63 GiB | 1x V100 32GB / RTX 5090 32GB (100 % en VRAM + drafter) |
| `llama3_3_70b_instruct_uncensored_vtq_t4.gguf` | VTQ_T4 uniforme (~4,13 bpw, SQNR 22,3 dB) | 33,89 GiB | A6000 48GB / A100 80GB en VRAM completa o configuracion hibrida de 3 vias en 32GB |
| `llama3_2_1b_instruct_vtq_t4.gguf` | Llama-3.2-1B-Instruct, VTQ_T4 | 615 MiB | Drafter de decodificacion especulativa incluido |

## Arquitectura y entrenamiento
La red subyacente es Llama-3.3-70B-Instruct de Meta, un transformer denso con atencion por grupos (GQA) y contexto de 128K tokens. Sobre ese modelo, el autor original huihui-ai aplico "abliteration": una modificacion de pesos de tipo rank-one que elimina las direcciones de representacion asociadas al rechazo, de modo que el modelo deja de negarse a responder peticiones que el ajuste original filtraba. No es reentrenamiento con nuevos datos, sino una intervencion de pesos sobre el checkpoint Instruct ya alineado.

Sobre ese checkpoint, karwin7664 aplica la cuantizacion VTQ 1.0, un metodo "calibration-free" de vectores y lattice descrito en el repositorio VTQ, que genera pesos GGUF v3 con precisiones mixtas por bloque (T3 para capas FFN, T3P5 para atencion, T4 para la cabeza de salida, o T4 uniforme en la variante grande). Se anade un drafter autoregresivo (`unsloth/Llama-3.2-1B-Instruct`) cuantizado para decodificacion especulativa, que acelera la generacion verificando propuestas de tokens en bloque. La card indica que todos los artefactos se verificaron de extremo a extremo en GPU fisica (generacion coherente EN + KO y verificacion especulativa sin perdida) con sumas SHA256 en `SHA256SUMS.txt`. No se publican detalles de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO especificas mas alla de la herencia del modelo base.

## Capacidades
- Generacion de texto en ingles y coreano verificados; multilingue segun lo heredado de Llama 3.3 (no documentado en la ficha).
- Razonamiento, matematicas y generacion de codigo propios de Llama-3.3-70B-Instruct, sin cuantificar de forma independiente.
- Estilo conversacional Instruct con modo de respuesta sin negativa a peticiones (abliterated), pensado para casos donde el filtrado del modelo original es un obstaculo.
- Decodificacion especulativa mediante el drafter Llama-3.2-1B incluido: reduce latencia por token en configuraciones con VRAM suficiente.
- Capacidad de function calling y agentes heredada del modelo base (Llama 3.3 soporta tool calling); no esta verificado explicitamente por el autor en esta distribucion.
- Compatible con endpoints que esperan modelos `endpoints_compatible` de Hugging Face.
- Ejecucion sobre arquitecturas NVIDIA Volta (sm_70) en adelante via CUDAXceed / VoltaXceed-Dense y conectores Turing, Ampere, Ada, Hopper y Blackwell.

## Casos de uso
- Generacion de codigo sin restricciones en un entorno local: cargar la variante T3 en una V100 32 GB o RTX 5090 y usarla como asistente de programacion con 128K de contexto heredado, sin depender de APIs externas ni de filtros de contenido.
- Investigacion sobre alineacion y "jailbreak": comparar el checkpoint abliterated con el original de Meta para medir cuanto se elimina la negativa, como caso de estudio de evaluacion de seguridad de LLMs.
- Redaccion creativa y contenido de ficcion sensible: historias con violencia, temas adultos o personajes moralmente ambiguos sin que el modelo se niegue o cambie de tono.
- Analisis de texto en idiomas con bajo nivel de filtrado: la generacion coherente en coreano verificada por el autor permite procesar corpus KO sin recurrir a un modelo especifico de ese idioma.
- Despliegue on-premise con VRAM limitada: la variante T3 cabe en una unica GPU de 32 GB con el drafter cargado, lo que facilita entornos con V100 o RTX 5090 en lugar de clusters de A100.
- Inferencia con requisitos de baja latencia: activar decodificacion especulativa con el drafter de 1B para acelerar la generacion en tanda pequena, adecuado para chat interactivo.
- Evaluacion de cuantizaciones VTQ: usar la variante T4 uniforme (~4,13 bpw, SQNR 22,3 dB) para medir el impacto de la cuantizacion en tareas de codigo y razonamiento frente a FP16.

## Benchmarks y rendimiento
La card del autor incluye datos de throughpout medidos en hardware fisico (V100 32GB, conjuntos `sparkDash` EN y `sparkDash-KO`, best-of-3). Solo esta parcialmente disponible en la informacion proporcionada:

| Configuracion | Suite | Temp | Rendimiento (tok/s) | Notas |
|---|---|---|---|---|
| V100 32GB · VTQ_T3 (AR puro) | sparkDash EN Code | 0,0 | 15,41 | 1,00 (baseline, 100 % en VRAM) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Tampoco se dispone de datos del resto de filas de la tabla del autor (variantes T4, configuraciones con drafter o spit KV).

## Requisitos de hardware
- VRAM estimada para inferencia: 26,63 GiB (VTQ_T3) o 33,89 GiB (VTQ_T4), mas ~615 MiB del drafter y la KV cache.
- GPUs recomendadas: V100 32GB, RTX 5090 32GB (100 % en VRAM con drafter); A6000 48GB o A100 80GB para la variante T4 en VRAM completa. Tambien soportadas arquitecturas Turing, Ampere, Ada, Hopper y Blackwell via los forks CUDAXceed.
- Configuracion hibrida: en GPUs de 32GB se puede ejecutar la variante T4 con un reparto de 3 vias (hibrido).
- Cabe en consumer GPU: si, en RTX 5090 32GB con la variante T3; no cabe en la mayoria de GPUs de 24GB por debajo de T3 (no hay cuantizaciones mas agresivas documentadas).
- Opciones de despliegue: CUDAXceed (hub unificado), VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense y motores `vx` completos con MoE + Dense. No se documenta compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: 15,41 tok/s en V100 32GB con VTQ_T3 sin drafter (dato del autor). El resto de configuraciones no se detalla en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VX-Llama-3.3-70B-Instruct-Uncensored-VTQ | 70B densos | 128K heredado (no verificado) | llama3.3 | GGUF VTQ + motores CUDAXceed | Cuantizado a ~4 bpw, sin filtros, drafter 1B incluido |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70B densos | 128K | llama3.3 | safetensors HF | Modelo base sin cuantizar, FP16 en ~140GB |
| Llama-3.3-70B-Instruct (Meta) | 70B densos | 128K | llama3.3 | FP8, particiones oficiales | Version oficial con filtros de RLHF |
| Llama-3.2-3B-Instruct | 3B densos | 128K | llama3.3 | multiples formatos | Alternativa ligera, con filtros, menor calidad |

Frente al checkpoint abliterated original, esta version aporta cuantizacion VTQ (~4,13 bpw) para reducir de ~140 GB a 26,6–33,9 GiB y anade un drafter de decodificacion especulativa. Frente a Llama-3.3-70B-Instruct oficial, el precio es que el ecosistema de ejecucion se limita a CUDAXceed y derivados.

## Limitaciones y advertencias
- La abliteracion elimina los mecanismos de rechazo: el modelo puede generar contenido sensible o inapropiado sin aviso, con implicaciones de seguridad, legales y reputacionales en produccion.
- Riesgo de alucinacion y de respuestas inseguras aumentado respecto al Instruct oficial, al haber perturbado los pesos del ajuste de alineamiento.
- No se documentan idiomas soportados de forma oficial; solo ingles y coreano verificados por el autor. La calidad multilingue en otros idiomas no esta evaluada.
- La licencia Llama 3.3 Community License impone restricciones de uso comercial para empresas con mas de 700 millones de usuarios activos mensuales y requiere mantener las atribuciones; revise las condiciones antes de desplegar.
- La distribucion depende del formato GGUF VTQ y de los motores CUDAXceed / VoltaXceed: no es un GGUF estandar que pueda cargarse con llama.cpp ni Ollama. El soporte fuera de GPUs NVIDIA no esta documentado.
- Las especificaciones de parametros son heredadas; el autor no ha verificado recuento de parametros.
- El modelo esta muy orientado a GPUs con arquitectura de tensor cores; la cuantizacion T3 puede degradar tareas de razonamiento o codigo frente a FP16 (SQNR 22,3 dB en T4).
- El repositorio tiene 0 likes y 2.584 descargas, con elevado tamano y complejidad operativa: la trazabilidad del linaje (abliterated -> VTQ) recae en el usuario.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-Llama-3.3-70B-Instruct-Uncensored-VTQ
- Modelo base: https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Drafter: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- VTQ (quantizer): https://github.com/wjsghk7664/VTQ
- Simulador y setup interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (@CudaXceed): https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
