# imprintlabs/Swift-Qwen4-35B-A3B-MLX-Imprint

## Resumen

Swift-Qwen4-35B-A3B-MLX-Imprint es una cuantizacion MLX de precision mixta calibrada del modelo ukisai/Swift-Qwen4-35B-A3B, publicado por imprintlabs. Se trata de una variante optimizada para Apple Silicon que combina la cuantizacion calibrada con imatrix de imprintlabs con los deltas de atencion de Swift, que reducen el numero de tokens de razonamiento entre un 40 % y un 68,5 %. El objetivo es ofrecer calidad cercana a 4 bits con velocidad de 3 bits en Macs de 32 GB de RAM.

El modelo parte de la arquitectura Qwen4-35B-A3B, un transformer MoE con 55.964.573.296 parametros totales segun los safetensors del repositorio. El repositorio ocupa 27,0 GB y esta etiquetado como cuantizacion de 3 bits con precision mixta. Segun la model card, alcanza 548K de contexto en RAM (434K con vision activada) sobre Splash 1.8.0 sin modificaciones.

Su relevancia actual radica en que resuelve el compromiso entre tamano, calidad y velocidad en hardware de consumo Apple: el modelo cabe completamente residente en 32 GB, mantiene una perplexity de 1.541 (mejor que UD-IQ4_XS) y logra 77,4 tok/s en modo thinking sobre un M4 MacBook Air sin ventilador, con 11 de 12 tareas resueltas en una suite de codigo y matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con deltas de atencion Swift |
| Parametros totales | 55.964.573.296 |
| Parametros activos | no disponible |
| Longitud de contexto | 548K en RAM (434K con vision) |
| Tipos de cuantizacion | 3 bits con precision mixta calibrada (imatrix), estado bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion MLX de precision mixta del checkpoint ukisai/Swift-Qwen4-35B-A3B, que a su vez deriva de Qwen/Qwen4-35B-A3B. La modificacion de Swift afecta unicamente a las 130 matrices densas de atencion: todos los expertos enrutados, el experto compartido, las puertas de hiperconexion, la tabla PLE, el lm_head, la torre de vision y la plantilla de chat permanecen identicos al modelo base. Sobre esas 130 matrices se aplican los deltas BF16 de theideaisthere/Qwen4-35B-A3B-Swift-Delta.

La cuantizacion de imprintlabs aplica calibracion imatrix con precision mixta para reducir la deriva de logits: segun la model card, la cuantizacion estandar de 3 bits sin calibrar presenta una deriva 12 veces peor. El resultado ocupa 27,0 GB, frente a los 32,9 GB de UD-IQ4_XS y los 34,8-35,2 GB del MLX 4-bit oficial. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset original de Qwen4-35B-A3B, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo thinking con niveles de esfuerzo configurables: none, low, high y xhigh.
- Razonamiento conciso gracias a los deltas Swift: entre un 40 % y un 68,5 % menos de tokens de pensamiento y cero bucles de razonamiento de 55K en 8 pruebas.
- Codigo y matematicas: 11 de 12 tareas resueltas en la suite ejecutable del autor con thinking=high.
- Entrada de imagenes (pipeline image-text-to-text): la torre de vision es identica al modelo base y se activa eliminando la opcion --language-only.
- Soporte de tool calling y function calling, segun la model card en el nivel none para boilerplate instantaneo.
- Conversaciones multi-turno con cache persistente: turnos repetidos de 20K en codigo son 19,5 veces mas rapidos (de 261 s a 13,4 s) con salidas identicas bit a bit.
- Decodificacion especulativa mediante el modelo draft incoai/Qwen4-35B-A3B-DFlash2 sobre Splash 1.8.0.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento y codigo en local sobre Mac de 32 GB: el modelo cabe residente con 548K de contexto y resuelve tareas de codigo y matematicas en 49,6 s de media por tarea resuelta con thinking=high, lo que lo hace adecuado para desarrollo asistido sin conexion.
- Sesiones de programacion multi-turno: con --persistent-cache y --cached-states exact, los turnos repetidos de 20K tokens pasan de 261 s a 13,4 s, ideal para iteracion rapida sobre un mismo fichero o repositorio.
- Edicion de bugs en produccion: la model card reporta 3 de 3 ediciones multi-bug resueltas en 12,8 s, un 43 % mas rapido que el Imprint base, apropiado para parcheo asistido en pipelines de CI/CD locales.
- Analisis de imagenes y documentos: al eliminar --language-only se habilita la entrada de imagenes con 434K de contexto en RAM, util para extraer informacion de capturas, diagramas o documentos escaneados.
- Boilerplate y tool calling instantaneo: con thinking=none el modelo iguala al Imprint base (6 de 12) y responde sin cadena de pensamiento, adecuado para generacion de plantillas, scaffolding y llamadas a funciones en agentes.
- Evaluacion de razonamiento profundo: con thinking=xhigh y presupuestos de max_tokens de 16K o superiores, el modelo mantiene cero bucles de razonamiento de 55K, apropiado para problemas complejos con presupuesto amplio.
- Despliegue de agentes multi-paso en Apple Silicon: la combinacion de tool calling, contexto largo y decodificacion especulativa permite orquestar agentes que mantienen estado entre pasos sin salir de la maquina.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un M4 MacBook Air de 32 GB sin ventilador, con Splash 1.8.0 y el draft incoai/Qwen4-35B-A3B-DFlash2, en modo thinking=high:

| Configuracion | Velocidad thinking | Codigo y matematicas (high) | Tiempo medio por tarea resuelta | Contexto en RAM |
|---|---:|---:|---:|---:|
| Splash + unsloth/UD-IQ4_XS | 61,2 tok/s (n=1) | 8 / 12 | 71,2 s | 295K |
| Splash + Imprint (Qwen4 base) | 76,1 tok/s | 4 / 12 | 201,7 s | 548K |
| Splash + Swift-Imprint (este repo) | 77,4 tok/s | 11 / 12 | 49,6 s | 548K |

Datos adicionales de la model card:

| Metrica | Valor |
|---|---|
| Perplexity (PPL) | 1,541 (mejor que UD-IQ4_XS) |
| Deriva de logits frente a 3-bit sin calibrar | 12 veces menor |
| Bucles de razonamiento de 55K | 0 / 8 |
| Reduccion de tokens de pensamiento | 40 % a 68,5 % |
| Thinking=low | 8 / 12 resueltas, 40,4 s por tarea |
| Thinking=xhigh con tope de 8K | 7 / 12 resueltas |
| Thinking=none | 6 / 12 (igual que Imprint base) |
| Referencia no-thinking: llama.cpp + UD-IQ4_XS | 21,4 tok/s (16K probado) |
| Referencia no-thinking: Splash + UD-IQ4_XS | 72,6 tok/s (295K) |
| Referencia no-thinking: Splash + Imprint | 83,7 tok/s (548K) |

## Requisitos de hardware

- RAM: 32 GB para mantener el modelo completamente residente con 548K de contexto (434K con vision). El repositorio ocupa 27,0 GB.
- GPU: Apple Silicon M3 o superior obligatorio para Splash 1.8.0; los Macs M1 y M2 no estan soportados por Splash.
- Sistema operativo: macOS 26.4 o superior.
- Cabe en GPU de consumo Apple: si, en Macs de 32 GB (M4 MacBook Air validado). No se reportan pruebas en M3/M4 Pro/Max ni en M5/M6.
- Opciones de despliegue: Splash 1.8.0 (recomendado y validado), con soporte de modelo draft para decodificacion especulativa. La compatibilidad con mlx-lm u oMLX con tamanos de grupo mixtos no ha sido verificada de forma independiente.
- Latencia y throughput: 77,4 tok/s en thinking sobre M4 MacBook Air de 32 GB; 83,7 tok/s en modo no-thinking con Imprint; 49,6 s por tarea resuelta en la suite de 12 tareas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto en RAM | Calidad (suite 12 tareas) | Velocidad thinking | Licencia |
|---|---|---:|---:|---:|---|
| Swift-Qwen4-35B-A3B-MLX-Imprint | 55,96B (MoE) | 548K | 11 / 12 | 77,4 tok/s | apache-2.0 |
| imprintlabs/Qwen4-35B-A3B-MLX-Imprint | 55,96B (MoE) | 548K | 4 / 12 | 76,1 tok/s | apache-2.0 |
| unsloth/UD-IQ4_XS (GGUF) | 55,96B (MoE) | 295K | 8 / 12 | 61,2 tok/s (n=1) | no disponible |
| ukisai/Swift-Qwen4-35B-A3B-MLX-4bit | 55,96B (MoE) | no disponible (34,8-35,2 GB, no residente en 32 GB) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere Apple Silicon M3 o superior y macOS 26.4 o superior; no funciona en M1 ni M2 con Splash.
- La compatibilidad con mlx-lm y oMLX con tamanos de grupo mixtos no ha sido verificada de forma independiente; el autor solo valida Splash 1.8.0.
- Los benchmarks proceden del propio autor y se ejecutaron en un unico M4 MacBook Air de 32 GB; no hay validacion de terceros ni resultados en M3/M4 Pro/Max o M5/M6.
- El dato de 61,2 tok/s de UD-IQ4_XS es n=1, mientras que las cifras de Imprint son medias de N=5 con refrigeracion; la comparacion de velocidad no es completamente homogenea.
- Con thinking=xhigh y un tope de 8K tokens el rendimiento cae a 7 de 12 tareas resueltas, por lo que no se recomienda forzar xhigh en cada turno.
- Riesgo de alucinacion: no se documenta en la informacion disponible; aplican los riesgos habituales del modelo base Qwen4-35B-A3B.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de los deltas Swift de terceros antes de desplegar en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/imprintlabs/Swift-Qwen4-35B-A3B-MLX-Imprint
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano sin deltas Swift: https://huggingface.co/imprintlabs/Qwen4-35B-A3B-MLX-Imprint
- Deltas Swift: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Swift-Delta
- Modelo draft para decodificacion especulativa: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Repositorio Splash: https://github.com/incoai/splash
