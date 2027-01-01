# changh95/fastwam-base-p150

## Resumen
fastwam-base-p150 es un paquete de kernels persistentes ("megakernel") para ejecutar el modelo FastWAM (World-Action Model para robotica) sobre aceleradores Tenstorrent Blackhole, en concreto las tarjetas p150 y QuietBox 2 p300c. Lo publica el usuario changh95 y deriva del modelo base lerobot/fastwam_base, ambos bajo licencia Apache 2.0. No es un modelo entrenado desde cero, sino una implementacion compilada y optimizada de inferencia para silicon Tenstorrent mediante ttnn y tt-metal.

FastWAM combina un backbone de difusion de video Wan2.2-TI2V-5B con un experto ActionDiT de tipo Mixture-of-Transformers (MoT) que genera acciones roboticas mediante flow matching. El paquete descompone el pipeline en tres programas de dispositivo (VAE_ENC, VIDEO_PREFILL y ACTION_LOOP) que se reproducen desde trazas de Metal y evitan recompilaciones entre peticiones, con latencias medianas de 34,93 ms a 61,75 ms por paso de politica segun el numero de pasos Euler.

Su relevancia actual radica en que demuestra inferencia de un world-action model de 5B en un unico chip Blackhole con precision bfloat8_b y PCC superior a 0,9999 frente a la referencia, lo que acerca estos modelos de robotica a entornos de despliegue embebido con latencia por debajo de 100 ms en bucle cerrado.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (Wan2.2-TI2V-5B Video DiT, 30 capas) + ActionDiT MoT experto (30 capas, D=1024, 24 cabezas x 128, FFN 4096) con flow matching; VAE encoder Wan2.2 2D colapsado |
| Parametros totales | no disponible (el backbone de video corresponde a Wan2.2-TI2V-5B; no se publica el recuento exacto del conjunto) |
| Parametros activos | no disponible |
| Longitud de contexto | 160 tokens de contexto compilado (128 tokens de texto UMT5 + 1 de propiocepcion, 129 validos); 98 tokens de video validos (rejilla 1x7x14, rellenada a 128); horizonte de accion de 32 tokens |
| Tipos de cuantizacion | bfloat8_b (arenas de 8 bancos, fidelidad HiFi2 con HiFi4 en reducciones de norma y atencion); KV cache en bfp8; pesos VAE en bfloat8_b |
| Idiomas soportados | no disponible (el prompt de tarea se codifica con UMT5 en host; no se declaran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete de kernels y trazas Metal con digest eb06570a8d4b115b; los pesos no se incluyen en el repo y se descargan en tiempo de ejecucion desde lerobot/fastwam_base |

## Arquitectura y entrenamiento
El modelo sigue un diseno de world-action model: un codificador VAE de Wan2.2 procesa dos camaras RGB de 224x224 (agentview y wrist, concatenadas a 224x448), un codificador de propiocepcion de 8 dimensiones y el texto de tarea codificado con UMT5 alimentan un Video DiT de 30 capas (Wan2.2-TI2V-5B). En paralelo, un ActionDiT de 30 capas con dimension 1024 y FFN de 4096 actua como experto MoT y genera 32 tokens de accion mediante flow matching con pasos Euler configurables.

La implementacion en Blackhole usa programas genericos persistentes de ttnn reproducidos desde trazas de Metal. El VAE_ENC emplea desplazamiento horizontal asociativo en FPU, decimacion por stride 2, multidifusion de pesos en 8 bancos bfloat8_b y AvgDown3D al 100% en FPU, con una atencion intermedia de 392 tokens y un coste de 5,26 ms (9,14x de aceleracion, PCC 0,999938). VIDEO_PREFILL usa un pipeline dual-group de 88 nucleos mas 22 Dual-NoC con alimentador de pesos conmutado en 8 bancos, un FFN.2 residente al 100% en DST, tabla CB_OPTAB en L1 y multidifusion vertical de KV 4x, con 26,22 ms y 273,7 GB/s de DRAM total. ACTION_LOOP elimina barreras globales mediante tres bandas disjuntas enlazadas en multi-hub, con cache KV bfp8 distribuida en L1 y control `fa/ctrl` sellado de 128 B para variar el numero de pasos N entre 1 y 16 sin recompilar: 3,52 / 12,45 / 30,33 ms para N = 1 / 4 / 10 y PCC posterior al posprocesado de 0,999907.

No se proporcionan datos de entrenamiento (tokens, composicion del dataset, RLHF o DPO) en la informacion disponible; el paquete solo aporta el port de inferencia. Los parametros compilados fijos son la rejilla de trabajadores 11x10, 2 camaras, 98 tokens de video validos, bucket de contexto 160, 30 capas de video, 30 capas de accion, horizonte de 32 tokens y fidelidad HiFi2; los parametros en tiempo de ejecucion son num_steps (1..16, por defecto 10), sigma_shift (>0, por defecto 5,0), seed (42 por defecto), imagenes, estado y prompt, y postprocesado MIN_MAX con conmutacion de pinza.

## Capacidades
- Generacion de acciones roboticas de 32 pasos a partir de dos vistas de camara, estado propioceptivo de 8 dimensiones y una instruccion textual.
- World modeling implicito mediante el backbone de difusion de video Wan2.2-TI2V-5B de 30 capas.
- Control de difusion por flow matching con pasos Euler ajustables entre 1 y 16 sin recompilacion de kernel.
- Condicionamiento multimodal: vision (2 camaras de 224x224), propiocepcion y lenguaje mediante UMT5.
- Ejecucion de bajo nivel en silicon Tenstorrent mediante megakernels persistentes y trazas Metal.
- Soporte de API HTTP con endpoint `POST /predict` para inferencia en linea.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso generico ni otros idiomas distintos del ingles implicito en el codigo de kernel.

## Casos de uso
- Manipulacion robotica en simulacion LIBERO-Spatial: el paquete incluye una demo en bucle cerrado sobre MuJoCo con dos camaras y logra 17/20 exitos (85,0%, IC de Wilson del 95% [64,0%, 94,8%]) con latencia mediana de 61,85 ms por llamada sobre un unico chip Blackhole.
- Control en tiempo real de brazos manipuladores en laboratorio: con N=1 el preset de 160 tokens de contexto responde en 34,93 ms medianos, adecuado para bucles de control por debajo de 50 ms en entornos de investigacion.
- Despliegue en hardware de bajo consumo energetico en borde: el modelo cabe en un chip p150 o QuietBox 2 p300c con rejilla escalable 11x10, lo que permite integrar politica y percepcion en un unico acelerador sin GPU.
- Evaluacion comparativa de world-action models: al mantener PCC superior a 0,9999 frente a la referencia, sirve como referencia reproducible en bfloat8_b para estudios de cuantizacion en robotica.
- Integracion como servicio de politica en un stack de robotica existente: la API HTTP `POST /predict` con parametros num_steps, sigma_shift y seed permite variar el muestreo sin recompilar el binario.
- Investigacion en flow matching y scheduling de pasos Euler: el control `fa/ctrl` sellado permite barrer N entre 1 y 16 en una misma traza Metal, útil para estudiar el compromiso entre latencia y calidad de accion.
- Prototipado de politicas de dos camaras con horizonte de 32 acciones en tareas de recogida y colocacion: la rejilla precompilada de 1x7x14 tokens de video es reutilizable directamente para tareas tipo LIBERO.

## Benchmarks y rendimiento
| Metrica | Valor |
|---|---|
| Exito en LIBERO-Spatial (demo en bucle cerrado) | 17/20 (85,0%), IC 95% de Wilson [64,0%, 94,8%] |
| Latencia de politica en la demo (N=10) | mediana 61,85 ms (p10 61,75 ms, p90 61,94 ms) sobre 92 llamadas |
| Preset ctx=160, N=1 | 34,93 ms medianos (p10 34,88 ms, p90 35,04 ms) |
| Preset ctx=160, N=4 | 43,92 ms medianos (p10 43,85 ms, p90 43,97 ms) |
| Preset ctx=160, N=10 | 61,75 ms medianos (p10 61,68 ms, p90 61,86 ms) |
| VAE_ENC | 5,26 ms, 9,14x de aceleracion, PCC 0,999938 |
| VIDEO_PREFILL | 26,22 ms, 273,7 GB/s de DRAM total |
| ACTION_LOOP | 3,52 / 12,45 / 30,33 ms para N = 1 / 4 / 10; 286,5 GB/s; PCC posprocesado 0,999907 |
| Arranque en frio y captura de traza Metal | 42,51 s; 64,0 ms de dispositivo (77,4 ms de RTT HTTP) con HTTP 200 |

No se han publicado resultados de benchmarks comparativos con modelos similares (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las metricas anteriores son de inferencia y de la demo propia.

## Requisitos de hardware
- Acelerador obligatorio: chip Tenstorrent Blackhole p150 o QuietBox 2 p300c; no se ejecuta en GPU convencional.
- Memoria: no se declara una cifra de VRAM o SRAM; el repo ocupa 1,0 GB y los pesos se descargan en tiempo de ejecucion desde lerobot/fastwam_base. Se requiere montar /dev/hugepages-1G y exponer /dev/tenstorrent/0 para ejecutar la imagen OCI.
- Rejilla de nucleos: 11x10 escalable (o 12x10 con eth), con 88 nucleos y 22 Dual-NoC en el pipeline de prefill.
- Despliegue: imagen OCI `tt-model/fastwam-base-p150:bdb5e7adaef5` (sha256 bdb5e7adaef5cb45dc894792a77bbd0cfd35354a3a47dc070f0e53505e5ef308) o servidor `tt-model serve changh95/fastwam-base-p150`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 34,93 a 61,75 ms por paso de politica en un chip; 77,4 ms de RTT HTTP en la prueba de humo; la demo en bucle cerrado utiliza una rejilla de trabajadores escalable de 11x10 en un chip.
- Throughput: no disponible como cifra de peticiones por segundo; solo se publican latencias y anchos de banda de memoria (hasta 286,5 GB/s en ACTION_LOOP).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| changh95/fastwam-base-p150 | Backbone Wan2.2-TI2V-5B + ActionDiT 30L (total no disponible) | 160 tokens de contexto, 98 de video, horizonte 32 acciones | 85,0% en LIBERO-Spatial; 34,93-61,75 ms por paso | Apache 2.0 | Repo HF con paquete de kernels para Blackhole p150/p300c |
| lerobot/fastwam_base | no disponible | no disponible | no disponible | no disponible en la ficha | Modelo base en HF de referencia |
| lerobot/fastwam_libero_uncond_2cam224 | no disponible | no disponible | Demo de pesos para LIBERO con 2 camaras | no disponible en la ficha | Pesos de demo en HF |

No se dispone de datos de otros world-action models comparables dentro de la informacion proporcionada; la comparacion se limita a los tres artefactos citados del ecosistema FastWAM.

## Limitaciones y advertencias
- El paquete no contiene los pesos: sin acceso a lerobot/fastwam_base en HF Hub en tiempo de ejecucion el despliegue falla; el detector de digest de kernel (eb06570a8d4b115b) debe coincidir.
- Dependencia total de hardware Tenstorrent Blackhole p150 o p300c; no hay rutas de despliegue en GPU documentadas.
- Parametros compilados fijos (2 camaras de 224x224, 98 tokens de video validos, bucket de contexto 160, 30+30 capas, horizonte de 32 acciones); cambiar la resolucion o el numero de camaras exige recompilar la traza.
- El prompt de tarea se codifica con UMT5 en host; no se declaran idiomas soportados ni evaluaciones multilingues, por lo que no se puede asumir rendimiento fuera del ingles.
- Riesgo de alucinacion no evaluado en la informacion disponible; el uso es de control robotico, donde un fallo de accion puede causar dano fisico: se recomienda validacion en simulacion antes de operar en hardware real.
- La unica metrica de exito publicada es de 20 episodios en LIBERO-Spatial (85,0% con IC amplio [64,0%, 94,8%]), muestra pequena y de un solo entorno.
- Las cifras de latencia dependen de la rejilla 11x10 y del preset ctx=160; no se garantizan con otras configuraciones de N o sigma_shift.
- Sesgos conocidos del modelo no disponibles; no se documentan analisis de sesgo ni composicion de datos de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las licencias y condiciones de los pesos base lerobot/fastwam_base y de Wan2.2 antes de produccion.

## Enlaces
- Repo Hugging Face del modelo: https://huggingface.co/changh95/fastwam-base-p150
- Modelo base: https://huggingface.co/lerobot/fastwam_base
- Pesos de la demo LIBERO: https://huggingface.co/lerobot/fastwam_libero_uncond_2cam224
- Paper: https://arxiv.org/abs/2603.16666
- Port en GitHub: https://github.com/changh95/tt-lerobot
- Video de la demo: https://huggingface.co/changh95/fastwam-base-p150/resolve/main/demo/fastwam_libero_spatial.mp4
- Poster de la demo: https://huggingface.co/changh95/fastwam-base-p150/resolve/main/demo/fastwam_libero_spatial_poster.png
- Manifiesto de metricas de la demo: demo/manifest.json
- Documentacion de la demo: demo/README.md
- Resultado de la prueba de humo: smoke_result.json
- Manifiesto de kernels: tt_kernel_manifest.json
