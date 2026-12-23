# 12ohan/mixfixer-ane-eq

## Resumen

MixFixer ANE EQ es un controlador neuronal de ecualización paramétrica para mastering de audio, desarrollado por el usuario 12ohan. A diferencia de los enfoques generativos de mastering offline, el modelo no reconstruye la forma de onda mediante un códec neuronal o un VAE: predice un vector de 8 ganancias interpretables que se mapean 1:1 a filtros biquad RBJ (Robert Bristow-Johnson) en el rango de ±8 dB a 44,1 kHz. El audio nunca pasa por un decodificador neuronal, lo que garantiza un procesamiento de fase mínima y un passthrough transparente a 0 dB.

La arquitectura se apoya en backbones de audio preentrenados (mispeech/ced-mini, mispeech/ced-tiny y HiDolen/Mini-BS-RoFormer) y se distribuye en formato CoreML, ONNX y safetensors. Su propuesta diferencial es la latencia ultrabaja: 2,12 ms en CPU puro para la variante ced_mini_44k v1.5, con 0 % de operaciones en GPU y sin contención de memoria unificada en Apple Silicon. Está pensado para ejecución en tiempo real en plugins de DAW, asistentes de escucha en vivo y dispositivos de baja potencia.

El modelo es relevante ahora porque demuestra que un enfoque híbrido (controlador neuronal compacto más DSP determinista) puede superar en fidelidad y latencia a los pipelines generativos de mastering, que degradan la señal al atravesar el VAE y compiten por recursos de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de audio preentrenado (CED mini/tiny, Mini-BS-RoFormer) con cabeza de predicción de 8 ganancias biquad RBJ |
| Parametros totales | 10.191.961 (ced_mini_44k); 5.896.345 (ced_tiny_44k); 4.882.126 (bs_roformer) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de análisis de 3,0 s (132.300 muestras a 44,1 kHz, n_fft=2048, hop_length=512, 62 bandas psicoacústicas) |
| Tipos de cuantizacion | FP32 (CoreML v1.5), FP16 (pesos safetensors y CoreML legacy), ONNX opset 17 |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, CoreML (.mlpackage), ONNX |

## Arquitectura y entrenamiento

MixFixer ANE EQ es un modelo híbrido de procesamiento de señal: un backbone neuronal de representación de audio (CED mini, CED tiny o Mini-BS-RoFormer, todos preentrenados y cuantizados) extrae características del espectrograma y una cabeza de regresión predice 8 ganancias continuas en [-8,0, +8,0] dB a 44,1 kHz. Esas ganancias se aplican mediante filtros biquad RBJ en precisión float64, de modo que la señal de audio original nunca se regenera. El pipeline es de audio a audio, con ventana de análisis de 3,0 s y 62 bandas psicoacústicas.

El entrenamiento utiliza el dataset amaai-lab/SonicMasterDataset y se apoya en los papers referenciados (arXiv:2508.03448, 2308.11957 y 2309.02612). La versión v1.5 corrige problemas de paridad de la v1: los exports CoreML "surgical FP32-norm" caían al 100 % en CPU-BNNS y sufrían errores de acumulación FP16 en patch_proj de hasta 2,94 dB, mientras que el FP16 puro desbordaba la varianza de LayerNorm en los residuales del transformer (absmax ~8.678), con errores de hasta 8,83 dB. La solución v1.5 usa exports CoreML en FP32 puro con paridad ≤ 0,000019 dB en 84 clips reales, a costa de ejecutar todo en CPU (235/235 operaciones CPU, 0 en ANE). La ejecución 100 % ANE en FP16 queda pendiente de un reentrenamiento v2 con residuales acotados.

## Capacidades

- Predicción ciega (sin prompt) de 8 ganancias de ecualización paramétrica en ±8 dB a 44,1 kHz, con conciencia estéreo.
- Procesamiento de audio en tiempo real con latencia de 2,12 ms (ced_mini_44k v1.5) y 1,57 ms (ced_tiny_44k v1.5) en CPU puro.
- Passthrough transparente a 0 dB y deriva mínima en masters limpios (0,24–0,27 dB de media).
- Mapeo directo de las ganancias a AVAudioUnitEQ (Apple) o scipy.signal.sosfilt, lo que permite inspección humana de cada banda.
- Controlador compatible con filtros biquad de fase mínima, sin artefactos de códec.
- Exportaciones multiplataforma: CoreML para Apple Silicon, ONNX opset 17 para Linux/Windows/VST3 y safetensors para PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de audio especializado.

## Casos de uso

- Plugins de DAW en tiempo real: el modelo predice las 8 ganancias en 2,12 ms en CPU, por lo que puede integrarse en un plugin de mastering que ajuste la ecualización mientras el usuario escucha, sin consumir GPU ni introducir latencia perceptible.
- Asistentes de escucha en vivo en Apple Silicon: al ejecutarse con 0 % de operaciones GPU y 0 % de contención de memoria unificada, puede convivir con otras aplicaciones exigentes (edición de vídeo, renderizado) en un Mac con chip M.
- Mastering automático de catálogos musicales: el pipeline de audio a audio con ventana de 3,0 s permite procesar lotes de pistas con un modelo de 39 MB, aplicando correcciones de tono reproducibles y auditables banda por banda.
- Preprocesado en pipelines de streaming: la variante ced_tiny_44k (1,57 ms) sirve para normalizar el balance tonal de emisiones en directo antes de la codificación, manteniendo la señal original intacta.
- Herramientas de accesibilidad auditiva: las ganancias interpretables en ±8 dB permiten generar perfiles de ecualización personalizados para usuarios con pérdida auditiva, con control humano de cada banda.
- Investigación en DSP neuronal: los baselines from-scratch incluidos (convnext_ane, tcn_spectral, conformer_44k) permiten reproducir ablaciones y comparar arquitecturas de controlador con el mismo protocolo de evaluación.
- Integración en VST3 multiplataforma: los exports ONNX con paridad ≤ 0,000001 dB frente a PyTorch facilitan portar el controlador a runtimes de Linux y Windows sin reentrenar.

## Benchmarks y rendimiento

| Modelo | Parametros | Latencia p50 (M5 Ultra) | ERB real sin fuga ↓ | Composite sin fuga ↓ | SonicMaster T1 AvgRed ↑ |
|---|---|---|---|---|---|
| ced_mini_44k v1.5 | 10.191.961 | 2,12 ms (CPU_ONLY) | 2,6178 dB (+36,38 %) | 1,8078 | +37,6 % PyTorch |
| ced_tiny_44k v1.5 | 5.896.345 | 1,57 ms (CPU_ONLY) | 2,6191 dB (+36,35 %) | 1,8083 | +37,5 % PyTorch |
| bs_roformer | 4.882.126 | 359,11 ms | 2,6896 dB (+34,63 %) | 1,7957 | +37,0 % |
| ced_ensemble (55/45) | 16.088.306 | 2,13 ms (CPU-BNNS legacy) | 2,6041 dB (+36,71 %) | 1,7949 | +37,4 % PyTorch |
| bs_ced_ensemble (50/50) | 10.778.471 | 359,99 ms | 2,6003 dB (+36,80 %) | 1,7567 | +36,9 % |
| convnext_ane (baseline) | 4.029.300 | 7,75 ms (ANE) | 2,8275 dB (+31,28 %) | 1,9276 | +26,1 % |
| tcn_spectral (baseline) | 3.249.736 | 31,81 ms (ANE) | 2,8063 dB (+31,80 %) | 1,9842 | +34,8 % |
| conformer_44k (baseline) | 5.223.625 | 0,69 ms (ANE) | 3,1166 dB (+24,25 %) | 2,0722 | +26,1 % |

Datos adicionales de paridad CoreML v1.5: error ≤ 0,000019 dB en 84 clips reales (ced_mini_44k) y ≤ 0,000027 dB en 70 clips (ced_tiny_44k). Deriva en masters limpios: 0,2717 dB (convnext_ane), 0,4964 dB (tcn_spectral) y 0,2104 dB (conformer_44k).

## Requisitos de hardware

- VRAM estimada: el modelo es tan pequeño que no requiere VRAM dedicada; los pesos FP16 ocupan entre 9,31 MB (bs_roformer) y 30,69 MB (ced_ensemble), y los paquetes CoreML FP32 entre 22,67 MB y 39,05 MB.
- GPU recomendadas: no necesita GPU. El diseño prioriza ejecución en CPU (0 % de operaciones GPU), por lo que cualquier CPU moderna sirve; en Apple Silicon se ejecuta en CPU-BNNS con 0 % de contención de memoria unificada.
- Cabe en cualquier GPU de consumo, aunque no es su objetivo; también cabe en dispositivos Apple de gama baja y en Raspberry Pi para tareas offline.
- Opciones de despliegue: CoreML (.mlpackage) en Apple Silicon, ONNX Runtime en Linux/Windows/VST3, PyTorch con safetensors para investigación y exportación a otros runtimes.
- Latencia y throughput: 2,12 ms p50 (ced_mini_44k v1.5), 1,57 ms p50 (ced_tiny_44k v1.5) y 359,11 ms (bs_roformer) medidos en M5 Ultra; el throughput no se ha publicado, pero a 2 ms por ventana de 3,0 s el procesamiento es muy superior al tiempo real.

## Comparativa con modelos similares

| Aspecto | MixFixer ANE EQ (ced_mini_44k v1.5) | SonicMaster (generativo offline) | Baselines from-scratch (conformer_44k) |
|---|---|---|---|
| Enfoque | Controlador neuronal + DSP biquad RBJ | VAE + diffusion/flow-matching de forma de onda | Backbone propio sin pesos preentrenados |
| Huella | 39,05 MB CoreML FP32 | 3,45 GB | 9,96 MB FP16 |
| Latencia | 2,12 ms CPU | Multi-segundo por clip | 0,69 ms ANE |
| Fidelidad en masters limpios | Deriva 0,24–0,27 dB, passthrough a 0 dB | El paso por VAE degrada FAD 2,3x y baja Mel SSIM de 0,838 a 0,574 | Deriva 0,2104 dB |
| Prompt | No (ciego) | Guiado por prompt para puntuación máxima | No |
| Licencia | Apache-2.0 | No disponible en la información | Apache-2.0 |
| Uso en tiempo real | Sí | No | Sí |

## Limitaciones y advertencias

- La ejecución 100 % ANE en FP16 no está disponible en v1.5: los exports CoreML actuales corren íntegramente en CPU (235/235 operaciones CPU) y la aceleración ANE real queda pendiente del reentrenamiento v2.
- El rango de corrección está acotado a ±8 dB en 8 bandas; no es adecuado para restauraciones que requieran cirugía espectral más agresiva.
- El modelo es ciego: no acepta prompts ni referencias de estilo, por lo que no puede dirigirse hacia un objetivo tonal específico.
- La ventana de análisis de 3,0 s implica que los cambios tonales muy localizados (transitorios cortos) pueden no capturarse con la misma precisión que en un análisis de grano fino.
- Riesgo de sobreajuste al dominio del dataset SonicMasterDataset; el comportamiento en géneros o grabaciones muy alejadas de la distribución de entrenamiento no está documentado.
- No se han publicado evaluaciones de sesgo ni de robustez frente a audio corrupto, ruido extremo o señales no musicales.
- La licencia Apache-2.0 permite uso comercial, pero los modelos base (mispeech/ced-mini, mispeech/ced-tiny, HiDolen/Mini-BS-RoFormer) tienen sus propias condiciones que conviene verificar antes de redistribuir pesos derivados.
- El modelo no procesa texto ni tiene capacidades multilingües; cualquier uso fuera de audio no está soportado.

## Enlaces

- Hugging Face: https://huggingface.co/12ohan/mixfixer-ane-eq
- Paper arXiv:2508.03448: https://arxiv.org/abs/2508.03448
- Paper arXiv:2308.11957: https://arxiv.org/abs/2308.11957
- Paper arXiv:2309.02612: https://arxiv.org/abs/2309.02612
- Dataset SonicMasterDataset: https://huggingface.co/datasets/amaai-lab/SonicMasterDataset
- Modelo base mispeech/ced-mini: https://huggingface.co/mispeech/ced-mini
- Modelo base mispeech/ced-tiny: https://huggingface.co/mispeech/ced-tiny
- Modelo base HiDolen/Mini-BS-RoFormer: https://huggingface.co/HiDolen/Mini-BS-RoFormer
