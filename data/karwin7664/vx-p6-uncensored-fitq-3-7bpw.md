# karwin7664/VX-P6-Uncensored-FITQ-3.7bpw

## Resumen
VX-P6-Uncensored-FITQ-3.7bpw es una cuantización GGUF-nativa de tipo FITQ-128 (Hadamard-trellis, sin calibración mediante imatrix) del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, derivado a su vez de Qwen/Qwen3.8-Flash-Next. Lo publica el usuario karwin7664 el 6 de diciembre de 2026 y contiene 176.943.899.520 parámetros totales, con arquitectura MoE según las etiquetas del autor, y un tamaño de repositorio de 90,8 GB repartido entre núcleo GPU de 60,08 GB a 3,82 bpw y PLE IQ4_NL residente en RAM de 28,80 GB. La receta aplica FITQ_T3P5 a gate/up/down, proyecciones densas Q8_0 sin pérdida y router en BF16 con SQNR de 19,18 dB.

Su relevancia actual reside en que ofrece un tier de inferencia optimizado específicamente para NVIDIA Volta (V100) mediante el motor VoltaXceed, al que añade un drafter universal mtp.vxd de 1,89 GB y soporte para decodificación especulativa con drafters auxiliares 4+1. Incluye además la eliminación de los filtros de rechazo típicos del modelo base, orientándose a casos de uso conversacional donde se necesita baja censura.

La compatibilidad no se extiende a llama.cpp estándar, ya que este no decodifica los tipos de tensor FITQ_T2..FITQ_T5 (códigos 58..63), por lo que el despliegue debe hacerse con CUDAXceed/VoltaXceed u otros forks Xceed.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiquetas del autor: moe, qwen4exp) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ-128 (FITQ_T2..FITQ_T5) Hadamard-trellis a 3,82 bpw; Q8_0 denso sin pérdida; BF16 router; IQ4_NL para PLE |
| Idiomas soportados | en, ko, zh |
| Licencia | other (qwen-community-1.0) |
| Formato de pesos | GGUF (nativo FITQ) + drafter mtp.vxd |

## Arquitectura y entrenamiento
El modelo base es Qwen3.8-Flash-Next, sobre el que orcarouter produjo la variante sin censura Qwen3.8-Flash-Next-Uncensored (etiqueta qwen4exp). La arquitectura es MoE con 176.943.899.520 parámetros totales; el número de parámetros activos por token no consta en la información disponible. Este repositorio no es un reentrenamiento, sino una cuantización de tercera generación sobre el modelo sin censura: FITQ-128 (Hadamard-trellis) sin calibración ni imatrix, aplicada a las matrices de los expertos (gate, up, down) con receta FITQ_T3P5, manteniendo proyecciones densas en Q8_0 y router en BF16 con un SQNR verificado de 19,18 dB.

El pipeline de cuantización está puesto a punto para VoltaXceed (feat/qfn-fitq-2p5-4p5, versión >= v0.1.8), con los tensores FITQ_T2..FITQ_T5 almacenados en GGUF y decodificados de forma nativa por el runtime. Se incluye además un drafter universal mtp.vxd (1,89 GB) para decodificación especulativa, y compatibilidad directa con drafters auxiliares 4+1 (karwin7664/vx-p6-ko-dmtp y karwin7664/vx-p6-ko-dflash2-gen3). El router en BF16 y el PLE en IQ4_NL residente en RAM (28,80 GB) completan una asignación mixta GPU/RAM pensada para maximizar el uso de tarjetas Volta con poca VRAM por unidad.

## Capacidades
- Generación de texto conversacional en inglés, coreano y chino.
- Modo conversacional multi-turno (etiqueta conversational) con el modelo ajustado sin censura (uncensored).
- Decodificación especulativa nativa mediante el drafter mtp.vxd incluido y drafters auxiliares 4+1.
- Compatible con endpoints estándar (etiqueta endpoints_compatible).
- Sin capacidades de visión, audio ni tool calling declaradas en la información disponible.

## Casos de uso
- Chat conversacional sin filtros de rechazo: el autor publica la variante Uncensored específicamente para eliminar las negativas por defecto del modelo Qwen, por lo que es adecuada en entornos de investigación que trabajen con contenido sensible controlado.
- Despliegue en infraestructura Volta existente: al estar calibrado para V100-16GB y V100-32GB con el runtime VoltaXceed, permite reutilizar hardware Volta que otros modelos gratuitos de este tamaño no pueden mover, con hasta 4-5 GPUs en NVLink.
- Investigación sobre cuantización Hadamard-trellis: el modelo actúa como caso reproducible de cuantización sin calibración (zero-imatrix) con métricas documetadas (KL media 0,01176 y argmax 96,7 % frente a Q8_0), útil para evaluar formulaciones FITQ-128.
- Inferencia de alta tasa de tokens en V100: los benchmarks del autor muestran 116,92 tok/s estrictos con MTP en 4× V100-16GB, lo que encaja en pipelines de generación masiva de texto independiente.
- Evaluación de drafters especulativos: la compatibilidad documentada con vx-p6-ko-dmtp y vx-p6-ko-dflash2-gen3 permite montar experimentos de throughput comparando drafter universal y auxiliares.
- Traducción y asistentes en coreano y chino: al ser los idiomas declarados (en, ko, zh), adecuado para aplicaciones monolingües o bilingües coreano-chino sin los reajustes de otro tier.

## Benchmarks y rendimiento
El autor documenta las siguientes métricas (verificadas sobre 307 posiciones de referencia Q8_0 y 4× V100-16GB en NVLink, GPU 2 a 877 MHz y GPUs 1/3/4/5 a 1053 MHz):

| Métrica | Valor |
|---|---|
| Teacher-forced KL vs Q8_0 | 0,01176 |
| KL mediana | 0,00021 |
| Acierto argmax | 297/307 (96,7 %) |
| SQNR del router BF16 | 19,18 dB |
| Throughput sin MTP | 71,24 tok/s |
| Throughput MTP estricto (--no-relax) | 116,92 tok/s |
| Throughput MTP relax (--relax 0,30) | 127,02 tok/s |
| Throughput drafter 4+1 aux — vx-p6-ko-dmtp | 123,46 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada: entre 64 y 80 GB en conjunto para carga completa (60,08 GB de núcleo en GPU más 28,80 GB de PLE en RAM).
- Configuraciones validadas por el autor: 4× V100-16GB (carga completa), 2× V100-32GB, 5× V100-16GB.
- GPU recomendadas: NVIDIA Volta (V100, Titan V) en modo nativo con VoltaXceed; también se listan forks compatibles para Ampere (A100, RTX 30), Turing (T4, 2080 Ti, Quadro RTX 6000/8000), Hopper (H100, H200, GH200), Ada (RTX 40, L40S, RTX 6000 Ada) y Blackwell (B200, B300, RTX PRO 6000, RTX 50) mediante CUDAXceed y sus forks.
- No cabe en una única GPU de consumo (2080 Ti, RTX 4090) sin repartir la carga.
- Despliegue: VoltaXceed / CUDAXceed (obligatorio para los tipos FITQ); llama.cpp estándar no soporta FITQ-128, y el autor recomienda karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL para ese caso.
- Throughput documentado: 71,24 tok/s sin MTP; 116,92 tok/s con MTP estricto; 127,02 tok/s con relax; 123,46 tok/s con drafter 4+1 auxiliar.
- El drafter mtp.vxd ocupa 1,89 GB adicionales.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-3.7bpw | 176,9 B (MoE) | no disponible | qwen-community-1.0 | Tier FITQ-128 para VoltaXceed, 90,8 GB |
| karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL | no disponible | no disponible | no disponible | Variante T4 compatible con llama.cpp estándar, mismo origen |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | Modelo base sin censura del que deriva esta cuantización |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | no disponible | GGUF estándar del modelo base sin censura |

Los dos últimos no tienen datos de parámetros ni contexto en la información disponible; la comparativa cuantitativa con alternativas de la misma categoría queda por tanto incompleta y debería completarse con las fichas de esos repositorios.

## Limitaciones y advertencias
- Dependencia estricta de VoltaXceed/CUDAXceed: llama.cpp estándar no decodifica los tipos FITQ_T2..FITQ_T5; usar el runtime erróneo produce fallo de carga.
- El modelo está derivado de una variante Uncensored, por lo que carece de filtros de seguridad estándar y no es adecuado para producción expuesta a usuarios finales sin moderación externa.
- Sesgos no documentados: el autor no publica análisis de sesgo ni alucinación.
- Solo idiomas inglés, coreano y chino; el castellano no está declarado como idioma soportado.
- Licencia "other" bajo qwen-community-1.0; deben revisarse las restricciones del texto de licencia antes de uso comercial.
- La cuantización FITQ-128 a 3,82 bpw introduce degradación medible (KL media 0,01176, argmax 96,7 %), aceptable en la mayoría de usos pero no equivalente al Q8_0 de referencia.
- Requiere repartir el modelo entre varias GPUs Volta (64-80 GB totales) o entre GPU y RAM para el PLE, con la penalización de latencia que supone.
- Datos ausentes en la model card: parámetros activos, longitud de contexto y benchmarks estándar, lo que dificulta su comparación directa con alternativas.
- Autor individual con un único voto positivo y 1415 descargas; el ecosistema se apoya en repositorios personales (wjsghk7664) sin auditoría externa conocida.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.7bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF base sin censura: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Tier compatible llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Runtime VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- X (Twitter): https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
