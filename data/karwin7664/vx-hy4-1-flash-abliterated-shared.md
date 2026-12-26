# karwin7664/VX-Hy4.1-flash-Abliterated-Shared

## Resumen

VX-Hy4.1-flash-Abliterated-Shared es un repositorio de ficheros auxiliares (sidecars) en formato GGUF v3 que acompañan a las distintas variantes cuantizadas VX-Hy4.1-flash-Abliterated-VTQ-*, todas derivadas de mazinb/Hy4.1-flash-Abliterated, una version "abliterated" (sin rechazos) de tencent/Hy4.1-flash. Lo publica el usuario karwin7664 dentro del ecosistema CUDAXceed/VoltaXceed, un conjunto de motores de inferencia en CUDA orientados a GPUs NVIDIA desde Volta (sm_70) hasta Blackwell (sm_120a/121a) con soporte nativo de arquitecturas MoE y densas.

El modelo subyacente es un MoE multimodal con 63.360.615.936 parametros totales segun los metadatos del Hub, capaz de procesar entrada imagen-texto y generar texto en ingles, coreano, chino y japones. Estos sidecars incluyen la tabla Engram en Q8_0, el codificador de vision en BF16 y un drafter DFly2.1 en Q8_0 para decodificacion especulativa, con un total de 69,28 GB (64,52 GiB) compartidos entre todas las variantes VTQ del mismo modelo.

La relevancia practica es acotada: no es un modelo entrenado desde cero, sino un paquete de artefactos de conversion y cuantizacion para un motor de inferencia concreto. Cualquier evaluacion debe considerarse conjuntamente con los shards VTQ que no se incluyen en este repositorio y con la licencia upstream tencent-hy-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (imagen-texto a texto), con tabla Engram, vision encoder y drafter DFly2.1 |
| Parametros totales | 63.360.615.936 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (Engram y DFly2.1), BF16 (vision); shards principales en VTQ 1.0 según la nomenclatura de los repos VTQ-* |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | other / tencent-hy-license (heredada del modelo base) |
| Formato de pesos | GGUF v3 (sidecars) y VTQ (shards principales, en repos separados) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal: los tags del repositorio indican "moe", "multimodal", "engram", "hy4.1-flash" y "hy_v4_flash". Las arquitecturas "abliterated" se obtienen eliminando o neutralizando direcciones de rechazo en los pesos de un modelo ya entrenado, sin reentrenamiento completo; en este caso el proceso se aplica sobre tencent/Hy4.1-flash y se publica como mazinb/Hy4.1-flash-Abliterated. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon etapas de RLHF o DPO.

Los ficheros de este repositorio no contienen el cuerpo principal del modelo: son sidecars generados mediante el script convert_hy41_abliterated_vtq.py en modo shared, con verificacion de cabecera GGUF v3, alineamiento y escalas de bloque finitas y no nulas. El componente DFly2.1 actua como drafter para decodificacion especulativa; Engram se almacena como tabla cuantizada Q8_0 y el codificador de vision conserva BF16 por ser pequeno (1,04 GB).

## Capacidades

- Generacion de texto multimodal: acepta imagen y texto como entrada y devuelve texto (pipeline image-text-to-text).
- Cuantizacion agresiva con VTQ 1.0 (calibration-free GGUF v3 vector/lattice) para reducir huella de memoria en GPUs de gama media.
- Variante "abliterated": el modelo base modificado elimina los mecanismos de rechazo tipicos, lo que afecta a la respuesta ante peticiones sensibles.
- Decodificacion especulativa mediante el sidecar DFly2.1 Q8_0, pensada para acelerar la generacion en los motores CUDAXceed/VoltaXceed.
- Multilingue limitado a en, ko, zh y ja.
- Soporte de tool calling, function calling, agentes o razonamiento multi-paso: no disponible en la informacion publicada.
- Capacidades de audio o modo "thinking": no disponible.

## Casos de uso

- Inferencia de vision-lenguaje en GPUs Volta o Ampere: el repositorio incluye el encoder de vision en BF16 y los motores VoltaXceed/AmpereXceed estan orientados a sm_70 y sm_80/86, permitiendo desplegar el modelo multimodal en V100 o A100 sin GPU de ultima generacion.
- Aceleracion de decodificacion con drafter DFly2.1: el sidecar de 0,85 GiB actua como modelo borrador para decodificacion especulativa en los shards VTQ principales, reduciendo latencia en generacion autoregresiva.
- Memoria de contexto extendida con Engram Q8_0: la tabla Engram (62,70 GiB) se mantiene en Q8_0 para conservar precision en representaciones auxiliares mientras los pesos del transformer se comprimen con VTQ.
- Despliegue en nodos de memoria justa: al separar los sidecars de los shards VTQ, es posible cargar solo los componentes necesarios (por ejemplo, vision o Engram) y ajustar el presupuesto de VRAM por componente.
- Pipelines de investigacion de IA sin restricciones: la vertiente "abliterated" y la etiqueta "uncensored" interesan a quien estudia el comportamiento de modelos sin alineamiento de rechazo, aunque debe verificarse legalmente con tencent-hy-license.
- Evaluacion comparativa de motores CUDAXceed: los sidecars incluyen SHA256SUMS.txt y verificacion de integridad de bloques GGUF v3, lo que facilita la reproduccion de experimentos entre forks (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 69,28 GB (64,52 GiB) en sidecars. Anadiendo los shards VTQ del modelo principal (63.360.615.936 parametros en escala Q8_0 nominal, ~63 GB) se supera ampliamente la capacidad de una GPU consumer individual; el reparto por componente permite escalar, pero Engram por si solo ocupa 62,70 GiB, lo que exige GPUs de 64 GB o superiores para cargarlo completo en un solo dispositivo.
- GPU recomendadas: A100 80 GB, H100 80 GB, B200; NVIDIA L40S o RTX 6000 Ada del lado profesional; Volta V100 o Titan V (sm_70) segun VoltaXceed; Turing (T4, 2080 Ti) segun TuringXceed.
- GPUs consumer: no cabe completo en ninguna consumer de 24 GB (RTX 4090) sin dividir componentes o dejar Engram en CPU; con RTX 5090 (32 GB) tampoco cabe completo.
- Opciones de despliegue: CUDAXceed (hub unificado) y los forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed; VTQ como herramienta de cuantizacion. vLLM, llama.cpp, Ollama o TGI no estan listados en la documentacion del repositorio.
- Latencia y throughput: no disponible. Los sidecars se describen como "tier-independent", compartidos entre todas las variantes VTQ-*, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VX-Hy4.1-flash-Abliterated-Shared (este repo) | 63.360.615.936 (metadatos) | no disponible | tencent-hy-license | Hugging Face, 0 descargas, 0 likes |
| mazinb/Hy4.1-flash-Abliterated | no disponible en esta ficha | no disponible | no disponible | Hugging Face (modelo base) |
| tencent/Hy4.1-flash | no disponible en esta ficha | no disponible | tencent-hy-license | Hugging Face (modelo raiz) |

Otros modelos de la misma categoria no se han identificado en la informacion proporcionada. La tabla se limita a la cadena de derivacion directa del propio repositorio.

## Limitaciones y advertencias

- Riesgo de alucinacion: no hay datos de evaluacion ni de seguridad publicados para este modelo.
- La modificacion "abliterated/uncensored" elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido sensible o inexacto en produccion.
- Cobertura idiomatica limitada a ingles, coreano, chino y japones; no se declara espanol.
- Longitud de contexto no especificada, por lo que no es posible garantizar rendimiento en conversaciones largas o analisis de documentos extensos.
- Licencia tencent-hy-license: aunque no es una licencia abierta estandar (no es Apache/MIT), sus restricciones concretas no se detallan en la informacion proporcionada; debe revisarse antes de uso comercial.
- Advertencia estructural: este repositorio contiene unicamente sidecars GGUF v3; sin los shards VTQ-* del mismo nombre no se puede ejecutar inferencia, y el uso de vLLM, llama.cpp, Ollama u otros motores no esta documentado. Depende exclusivamente del ecosistema CUDAXceed.
- Riesgo de disponibilidad: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que dificulta la validacion independiente del comportamiento declarado.
- Fiabilidad de verificacion: el CHECKSUM SHA-256 de Engram y Vision figura en la model card, pero no se dispone de auditoria externa que confirme la reproducibilidad de la conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Abliterated-Shared
- Modelo base (abliterated): https://huggingface.co/mazinb/Hy4.1-flash-Abliterated
- Modelo raiz: https://huggingface.co/tencent/Hy4.1-flash
- CUDAXceed (motor principal): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (Volta): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed (Turing): https://github.com/wjsghk7664/TuringXceed
- AmpereXceed (Ampere): https://github.com/wjsghk7664/AmpereXceed
- AdaXceed (Ada Lovelace): https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed (Blackwell): https://github.com/wjsghk7664/BlackwellXceed
- VTQ (cuantizador GGUF v3): https://github.com/wjsghk7664/VTQ
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks del ecosistema: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Resultado web adicional (Betaflight Configurator) no relacionado con el modelo: https://app.betaflight.uk.com/
