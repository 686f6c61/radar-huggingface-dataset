# 12ohan/mixfixer-ane-eq

## Resumen

MixFixer ANE EQ es un controlador neuronal de ecualizacion parametrica para mastering de audio desarrollado por el usuario 12ohan. A diferencia de los sistemas generativos de mastering que reconstruyen la forma de onda mediante VAE o modelos de difusion, este modelo predice un vector de 8 ganancias de filtros biquad RBJ (Robert Bristow-Johnson) en el rango ±8 dB, que se aplican directamente sobre la senal original mediante DSP clasico. El audio nunca pasa por un decodificador neuronal, lo que elimina artefactos de codec y garantiza un passthrough transparente cuando las ganancias son cero.

El modelo esta disenado para ejecutarse en la Neural Engine (NPU) de los Apple Silicon, con huellas de 11,52 MB a 19,71 MB en FP16 CoreML y latencias de 0,88 ms a 2,13 ms por ventana de analisis de 3 segundos a 44,1 kHz. Se construye sobre backbones preentrenados de la familia CED (mispeech/ced-mini y mispeech/ced-tiny) y Mini-BS-RoFormer, y se distribuye tambien en formato ONNX para runtimes Linux/Windows/VST3. Su relevancia actual radica en ofrecer mastering en tiempo real, ciego (sin prompt) y con bajo consumo de recursos en dispositivos de consumo, un nicho donde los modelos generativos resultan excesivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone neuronal (CED-mini, CED-tiny o Mini-BS-RoFormer) + cabeza de regresion que predice 8 ganancias de filtros biquad RBJ |
| Parametros totales | 5.896.345 (ced_tiny_44k), 10.191.961 (ced_mini_44k), 4.882.126 (bs_roformer), 16.088.306 (ced_ensemble), 10.778.471 (bs_ced_ensemble) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de analisis de 3,0 s (132.300 muestras a 44,1 kHz, n_fft=2048, hop_length=512, 62 bandas psicoacusticas) |
| Tipos de cuantizacion | FP16 (CoreML y pesos safetensors); FP32 para normas en los bundles CoreML |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, CoreML (.mlpackage), ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo sigue un enfoque de caja gris (gray-box): una red neuronal compacta analiza la senal de audio y predice 8 ganancias continuas en [-8,0, +8,0] dB para 8 bandas de un ecualizador parametrico con frecuencias fijas (50 Hz lowShelf, 125, 280, 650, 1500, 3200, 6500 Hz parametricas y 11000 Hz highShelf). Los filtros se implementan como biquads RBJ en precision float64, con tipos y factores Q compatibles 1:1 con AVAudioUnitEQ de Apple (lowShelf y highShelf con Q = 1/sqrt(2)) y con scipy.signal.sosfilt. La senal de audio no se regenera: solo se filtra, lo que garantiza procesamiento de fase minima y ausencia de coloracion por VAE.

El entrenamiento utiliza el dataset amaai-lab/SonicMasterDataset (shards 0..1863 para entrenamiento y 1874..1877 como conjunto de evaluacion estrictamente no visto, con 245 clips). El modelo base combina representaciones de mispeech/ced-mini, mispeech/ced-tiny y HiDolen/Mini-BS-RoFormer. Se incluyen tres baselines entrenados desde cero (convnext_ane, tcn_spectral y conformer_44k) para comparacion de arquitecturas. No se detalla en la informacion disponible el numero total de tokens de audio ni si se empleo RLHF o DPO, dado que el paradigma es de regresion supervisada sobre ganancias objetivo.

## Capacidades

- Prediccion ciega (sin prompt) de 8 ganancias de ecualizacion parametrica a partir de una ventana de audio estereo de 3 segundos.
- Procesamiento en tiempo real con latencias sub-2 ms en Apple Neural Engine (0,88 ms para ced_tiny_44k, 1,25 ms para ced_mini_44k, 2,13 ms para el ensemble dual-ANE).
- Ecualizacion con filtros RBJ de fase minima, compatibles con AVAudioUnitEQ y scipy.signal.sosfilt.
- Passthrough transparente con fuga nula cuando las ganancias predichas son 0 dB.
- Soporte de audio estereo con conciencia de canal.
- Exportacion multiplataforma via ONNX (opset 17) con paridad verificada de <= 0,000001 dB frente a PyTorch.
- Ejecucion en NPU de Apple Silicon con huella de memoria inferior a 32 MB en FP16, sin contencion de GPU ni de ancho de banda DRAM apreciable.
- No dispone de capacidades de generacion de texto, vision, tool calling ni agentes.

## Casos de uso

- Plugins de DAW en tiempo real: el modelo puede integrarse como controlador de un ecualizador parametrico en un plugin VST3/AU, prediciendo ganancias cada 3 segundos con latencia inferior a 2 ms en Apple Neural Engine, lo que permite ajustes de mastering durante la reproduccion sin interrumpir el flujo de audio.
- Asistentes de escucha en vivo: en aplicaciones de reproduccion musical en macOS o iOS, el modelo analiza la mezcla y aplica correcciones de balance tonal (sub, medios, presencia, aire) de forma automatica y sin prompt, manteniendo el audio original intacto.
- Mastering rapido en dispositivos de consumo: con huellas de 11-20 MB en FP16, cabe en la SRAM de la NPU de un iPhone o Mac y permite mastering local sin conexion ni GPU dedicada.
- Procesamiento por lotes en servidores Linux/Windows: mediante la exportacion ONNX, se puede integrar en pipelines de postproduccion para normalizar el balance tonal de catalogos musicales antes de la distribucion.
- Cadena de mastering hibrida: combinado con un limitador o compresor externo, el modelo actua como etapa de ecualizacion tonal automatica previa a la masterizacion final, con inspeccion humana de las 8 ganancias predichas.
- Investigacion en DSP neuronal: los baselines incluidos (convnext_ane, tcn_spectral, conformer_44k) permiten reproducir y comparar arquitecturas de controladores de EQ neuronal sobre el mismo conjunto de evaluacion.
- Prototipado de interfaces de audio accesibles: al no requerir prompt ni texto, el modelo puede alimentar herramientas de accesibilidad que ajusten el balance tonal de contenido hablado o musical para usuarios con deficiencias auditivas.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a evaluacion sobre 245 clips estrictamente no vistos de SonicMasterDataset (shards 1874..1877):

| Modelo | Parametros | Peso FP16 | Latencia ANE p50 (M5 Ultra) | Zero-Leakage Real ERB (↓) | Zero-Leakage Composite (↓) | SonicMaster T1 AvgRed (↑) |
|---|---:|---:|---:|---:|---:|---:|
| ced_mini_44k | 10.191.961 | 19,44 MB | 1,25 ms | 2,6178 dB (+36,38%) | 1,8078 | +36,2% |
| ced_tiny_44k | 5.896.345 | 11,25 MB | 0,88 ms | 2,6191 dB (+36,35%) | 1,8083 | +35,9% |
| bs_roformer | 4.882.126 | 9,31 MB | 359,11 ms | 2,6896 dB (+34,63%) | 1,7957 | +37,0% |
| ced_ensemble (55/45) | 16.088.306 | 30,69 MB | 2,13 ms | 2,6041 dB (+36,71%) | 1,7949 | +36,3% |
| bs_ced_ensemble (50/50) | 10.778.471 | 20,56 MB | 359,99 ms | 2,6003 dB (+36,80%) | 1,7567 | +36,9% |
| convnext_ane (baseline) | 4.029.300 | 7,68 MB | 7,75 ms | 2,8275 dB (+31,28%) | 1,9276 | +26,1% |
| tcn_spectral (baseline) | 3.249.736 | 6,20 MB | 31,81 ms | 2,8063 dB (+31,80%) | 1,9842 | +34,8% |
| conformer_44k (baseline) | 5.223.625 | 9,96 MB | 0,69 ms | 3,1166 dB (+24,25%) | 2,0722 | +26,1% |

Ademas, la model card reporta que el paso por el VAE de un sistema generativo de mastering degrada el FAD 2,3 veces y reduce el Mel SSIM de 0,838 a 0,574, frente a una deriva media de 0,24-0,27 dB en masters limpios para los modelos MixFixer.

## Requisitos de hardware

- VRAM/RAM: huella de 11,52 MB (ced_tiny_44k) a 19,71 MB (ced_mini_44k) en FP16 CoreML; 31,2 MB para el ensemble dual-ANE; 30,69 MB en pesos safetensors para ced_ensemble.
- GPU recomendadas: no requiere GPU; esta disenado para la Neural Engine de Apple Silicon (macOS 15+, CPU_AND_NE). En equipos sin NPU puede ejecutarse via ONNX en CPU.
- Cabe en GPU de consumo: si, aunque el objetivo principal es la NPU; el consumo de memoria es inferior a 32 MB en FP16.
- Opciones de despliegue: CoreML (.mlpackage) en macOS/iOS; ONNX Runtime en Linux/Windows/VST3; PyTorch con pesos safetensors.
- Latencia y throughput: 0,88 ms (ced_tiny_44k), 1,25 ms (ced_mini_44k), 2,13 ms (ced_ensemble) y 359,11 ms (bs_roformer) por ventana de 3 s en M5 Ultra. La model card indica 0,0% de contencion de GPU a 1-2 Hz en vivo y -0,99% de ancho de banda DRAM incluso a 422 Hz de carga.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Latencia | Calidad (Zero-Leakage Composite ↓) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| MixFixer ANE EQ (ced_ensemble) | EQ parametrica neuronal | 16.088.306 | 2,13 ms | 1,7949 | Apache 2.0 | Hugging Face, CoreML, ONNX |
| MixFixer ANE EQ (bs_ced_ensemble) | EQ parametrica neuronal | 10.778.471 | 359,99 ms | 1,7567 | Apache 2.0 | Hugging Face, CoreML, ONNX |
| Mastering generativo offline (SonicMaster) | VAE + difusion/flow-matching | no disponible | Multi-segundo por clip | no disponible | no disponible | Referenciado en la model card |
| Baselines desde cero (convnext_ane, tcn_spectral, conformer_44k) | Controladores de EQ alternativos | 3,2-5,2 M | 0,69-31,81 ms | 1,9276-2,0722 | Apache 2.0 | Incluidos en weights/baselines/ |

## Limitaciones y advertencias

- El modelo solo predice ganancias para 8 bandas con frecuencias y tipos de filtro fijos; no puede realizar ecualizacion dinamica, compresion, limitacion ni otros procesos de mastering.
- El rango de ganancia esta limitado a ±8 dB por banda, lo que puede ser insuficiente para material con desbalance tonal extremo.
- La ventana de analisis es de 3 segundos a 44,1 kHz; no se documenta comportamiento en otras frecuencias de muestreo.
- Es un modelo ciego: no acepta prompts ni instrucciones para dirigir el estilo de mastering.
- El rendimiento se ha evaluado sobre SonicMasterDataset; no hay datos publicados sobre generalizacion a otros generos o fuentes de audio.
- No se dispone de informacion sobre sesgos, alucinaciones (no aplica en el sentido textual) ni comportamiento con audio mono o multicanal distinto de estereo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base (mispeech/ced-mini, mispeech/ced-tiny, HiDolen/Mini-BS-RoFormer) antes de desplegar en produccion.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no existe validacion comunitaria independiente.
- Los bundles CoreML requieren macOS 15+ y estan orientados a CPU_AND_NE; el soporte en otras plataformas depende de la exportacion ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/12ohan/mixfixer-ane-eq
- Dataset: https://huggingface.co/datasets/amaai-lab/SonicMasterDataset
- Modelo base CED-mini: https://huggingface.co/mispeech/ced-mini
- Modelo base CED-tiny: https://huggingface.co/mispeech/ced-tiny
- Modelo base Mini-BS-RoFormer: https://huggingface.co/HiDolen/Mini-BS-RoFormer
- Paper arXiv 2508.03448: https://arxiv.org/abs/2508.03448
- Paper arXiv 2308.11957: https://arxiv.org/abs/2308.11957
- Paper arXiv 2309.02612: https://arxiv.org/abs/2309.02612
