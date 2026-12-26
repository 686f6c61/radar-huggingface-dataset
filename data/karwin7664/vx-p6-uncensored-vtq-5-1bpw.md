# karwin7664/VX-P6-Uncensored-VTQ-5.1bpw

## Resumen

VX-P6-Uncensored-VTQ-5.1bpw es una cuantizacion GGUF de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization), sin calibracion ni imatrix, del modelo Qwen3.8-Flash-Next en su variante sin censura de orcarouter, publicada por el usuario karwin7664. El modelo base es un transformer disperso de tipo MoE (mezcla de expertos) de 48 capas con 176.943.899.520 parametros totales, orientado a generacion de texto conversacional en ingles, coreano y chino.

La pieza diferencial es el formato de pesos: bloques GGUF v3 de 128 elementos con tipos nativos VTQ_T2..VTQ_T5 (identificadores 64 a 69) que se reordenan en tiempo de carga hacia super-tiles HMMA de Volta (mma.sync.aligned.m8n8k4). El resultado son 82,73 GB de shards de nucleo GPU a 5,26 bits por peso, mas 28,80 GB de PLE en IQ4_NL residente en RAM, pensados para Tesla V100 y Titan V mediante el motor VoltaXceed. Es relevante ahora porque demuestra una via de cuantizacion sin calibracion que mantiene SQNR de 28,37 dB en expertos MoE y recupera decodificacion especulativa con un drafter MTP incluido.

Conviene advertir de entrada de dos limitaciones importantes: el repositorio solo declara ingles, coreano y chino, y los tipos VTQ no son legibles por llama.cpp estandar, lo que restringe el despliegue al ecosistema Xceed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), 48 capas, con Linear Projection Experts (PLE) |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 sin calibracion (VTQ_T5 en gate/up y down de expertos, Q8_0 en proyecciones densas, BF16 en router), IQ4_NL para el PLE, 5,26 bpw efectivos |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (campo `license: other`) |
| Formato de pesos | GGUF v3 con tipos VTQ nativos (64..69); drafter en `.vxd` |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3.8-Flash-Next (`qwen4exp`, 48 capas) y se distribuye como cuantizacion sin reentrenamiento adicional: no hay informacion sobre el corpus, el numero de tokens ni las fases de RLHF o DPO del modelo base en la documentacion disponible. Lo que si se detalla es la receta de cuantizacion, que aplica VTQ_T5 a las proyecciones gate, up y down de los expertos enrutados del MoE y Q8_0 sin perdida a las proyecciones densas, con el router en BF16.

La innovacion tecnica esta en la ruta de ejecucion para Volta (`sm_70`): cada bloque GGUF de 128 elementos, divisible por filas, se reordena en carga mediante memcpy O(1) a super-tiles de 8 filas por 128 columnas compatibles con `mma.sync.aligned.m8n8k4`. Esto elimina el staging en memoria compartida (0 B de SMEM), las barreras entre warps, la multiplicacion de 32 bits y los planos residuales `xsum`, con un residuo central exacto de 0,0f en la ruta Direct-HMMA. Ademas se incluye un drafter universal `mtp.vxd` de 1,89 GB con decodificacion especulativa y un vocabulario de borrador de 64K.

## Capacidades

- Generacion de texto conversacional en ingles, coreano y chino.
- Razonamiento de varios pasos y generacion de codigo, sujeto a las capacidades del modelo base (no verificadas en esta ficha).
- Decodificacion especulativa con Multi-Token Prediction (MTP) mediante el drafter incluido `mtp.vxd`, y compatibilidad con drafters auxiliares de tipo `4+1`.
- Modo sin censura por herencia de la variante orcarouter, que relaja el rechazo de peticiones.
- Compatible con endpoints del Hub (`endpoints_compatible`).
- Soporte de tool calling y agentes: no disponible en la informacion.

## Casos de uso

- Asistente conversacional multilingue en ingles, coreano y chino: despliegue con VoltaXceed sobre V100 para atender chats con el modelo base sin censura de por medio, util en dominios donde el filtrado previo del modelo impide responder consultas tecnicas legitimas.
- Investigacion sobre cuantizacion sin calibracion: servir como referencia reproducible para medir la perdida de SQNR de VTQ_T5 frente a BF16 en expertos MoE, con un protocolo de 128 elementos por bloque.
- Evaluacion de decodificacion especulativa en GPUs Volta: con el `mtp.vxd` incluido y el vocabulario de borrador de 64K se pueden medir tasas de aceptacion y aceleracion frente a decodificacion autoregresiva.
- Procesamiento por lotes de documentos en coreano y chino: el modelo base de 48 capas con 176 mil millones de parametros permite tareas de resumen, extraccion y reescritura sobre lotes grandes en enginas compatibles con GGUF nativo.
- Estudio de sesgos y seguridad: al ser una variante sin censura, es util como sujeto de evaluacion academica de refusals y alineacion.
- Benchmarking de portabilidad CUDA: comparar la ejecucion Direct-HMMA en `sm_70` con las bifurcaciones para Turing, Ampere, Ada y Blackwell del mismo ecosistema.
- Generacion de borradores en pipelines de codigo: no confirmado por falta de datos sobre capacidades de programacion del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de calidad reportado por el autor es la relacion de senal-cuantizacion (SQNR) de los expertos MoE cuantizados a VTQ_T5: 28,37 dB en gate/up y 28,37 dB en down, valores que miden fidelidad de cuantizacion y no rendimiento de la tarea.

## Requisitos de hardware

- VRAM estimada: aproximadamente 96 GB para el nucleo GPU (82,73 GB de shards a 5,26 bpw) mas 28,80 GB de RAM del sistema para el PLE en IQ4_NL, y 1,89 GB adicionales para el drafter.
- Configuracion de referencia del autor: 6 x V100 de 16 GB o 3 x V100 de 32 GB, con 28,80 GB de RAM host.
- GPU compatibles segun el ecosistema Xceed: Volta (`sm_70`, objetivo nativo), Turing (`sm_75`), Ampere (`sm_80/86`), Ada (`sm_89`) y Blackwell (`sm_100a/120a/121a`).
- No cabe en GPUs de consumo individuales (RTX 4090 con 24 GB ni RTX 50 en configuracion tipica): el minimo viable es una configuracion multi-GPU.
- Opciones de despliegue: VoltaXceed (nativo), CUDAXceed (hub unificado) y las bifurcaciones TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed. llama.cpp estandar no soporta los tipos VTQ; para esa via existe la tier T4 IQ4_XS/IQ4_NL del mismo autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-5.1bpw | 176,94 B | no disponible | VTQ 1.0 (5,26 bpw) | qwen-community-license-1.0 | VoltaXceed / CUDAXceed |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | 176,94 B (base comun) | no disponible | IQ4_XS / IQ4_NL | qwen-community-license-1.0 | llama.cpp |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | 176,94 B (base comun) | no disponible | GGUF estandar | qwen-community-license-1.0 | llama.cpp |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | 176,94 B | no disponible | BF16 / original | qwen-community-license-1.0 | runners para transformers |

Todas las alternativas comparten el mismo modelo base; no se dispone de datos comparativos de rendimiento entre ellas.

## Limitaciones y advertencias

- Los tipos VTQ (64 a 69) son propietarios del ecosistema Xceed: no se pueden cargar en llama.cpp, Ollama ni otras herramientas GGUF estandar.
- El despliegue requiere mas de 100 GB entre VRAM y RAM del host, lo que descarta equipos de consumo.
- La variante "Uncensored" relaja los filtros de rechazo; puede generar contenido sensible y no es recomendable exponerla sin moderacion propia.
- La licencia qwen-community-license-1.0 impone obligaciones adicionales sobre el uso comercial frente a una licencia permisiva; conviene revisar el texto de LICENSE antes de integrarlo en producto.
- Los idiomas declarados son solo ingles, coreano y chino; no se garantiza castellano.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada, pero aplica el riesgo habitual de los modelos conversacionales.
- La ficha del autor se distribuye en ingles y coreano, sin version en castellano; la documentacion tecnica usable esta en esos dos idiomas.
- No hay datos de contexto maximo, parametros activos del MoE ni de rendimiento en tareas, lo que dificulta dimensionar la capacidad real de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-5.1bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar ko-dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar ko-dflash2-gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y guia de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta en X: https://x.com/CudaXceed
- Patrocinio del proyecto: https://github.com/sponsors/wjsghk7664
