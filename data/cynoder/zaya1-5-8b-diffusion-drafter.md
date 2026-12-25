# Cynoder/ZAYA1.5-8B-Diffusion-drafter

## Resumen
ZAYA1.5-8B-Diffusion-drafter es un conjunto de pesos auxiliares de decodificacion especulativa para el modelo Zyphra/ZAYA1.5-8B-Diffusion, desarrollado por Cynoder. No es un modelo autonomo: solo sustituye el componente encargado de proponer los siguientes tokens (el drafter) dentro del motor zaya-diffusion-engine, por lo que requiere los pesos originales de Zyphra para funcionar.

El objetivo es acelerar la inferencia en escenarios de alta concurrencia sin alterar la distribucion del texto generado, ya que el modelo base sigue verificando cada propuesta mediante verificacion de bloque sin perdida. Con 128 peticiones simultaneas en una NVIDIA B200, el motor pasa de 26.145 a 28.517 tokens por segundo; con 32 peticiones, de 16.254 a 17.284. Por debajo de 8 peticiones la mejora es practicamente nula.

Es relevante porque ilustra una tendencia practica en IA open source: publicar drafters especializados ligeros para modelos grandes ya existentes, de modo que los despliegues en produccion ganen rendimiento con un incremento minimo de complejidad. El archivo publicado ocupa unos 0,4 GB y sigue la licencia Apache-2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa sobre un modelo base de difusion (ZAYA1.5-8B-Diffusion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt); archivo drafter_cv_d1_l20.pt de 375.699.905 bytes |

## Arquitectura y entrenamiento
El drafter predice 7 tokens por pasada a partir de 8 filas de canvas (la receta original de Zyphra emplea 16) y esas filas se inyectan en la capa 20 de las 40 que tiene el modelo base, partiendo de un estado inicial entrenado. La verificacion final es la misma verificacion de bloque sin perdida del motor, de modo que el drafter afecta a la velocidad y no a la distribucion de la salida. Los pesos del modelo base permanecieron congelados durante el entrenamiento.

Los contextos de entrenamiento proceden de OpenR1-Math-220k, OpenThoughts-114k, codeforces-cots, OpenScienceReasoning-2, SWE-agent-trajectories, SWE-smith-trajectories, Magicoder-OSS-Instruct-75K, ultrachat_200k, hermes-function-calling-v1, ToolACE y tulu-3-sft-personas-instruction-following. El texto que el drafter aprendio a predecir fue generado por el propio ZAYA1.5-8B-Diffusion. No se emplearon prompts de benchmark en el entrenamiento, aunque si se compararon versiones del drafter sobre ellos. El archivo incluye el hash SHA-256 `ca9596f053b4218c07733269eb39058bb925a806399b683a8c5dfcc297b7649b`.

## Capacidades
- Aceleracion de la decodificacion del modelo ZAYA1.5-8B-Diffusion mediante propuestas de 7 tokens por pasada.
- Funcionamiento exclusivo en modo batched (`--batched`) dentro de zaya-diffusion-engine.
- Preservacion de la distribucion de salida gracias a la verificacion de bloque sin perdida.
- Mejora del rendimiento en regimen de alta concurrencia (a partir de 32 peticiones); sin efecto apreciable con 8 o menos.
- No aporta capacidades propias de generacion, vision, tool calling ni multilingues: estas dependen integramente del modelo base.
- Integracion mediante `huggingface_hub` y el servidor `engine.server` del repositorio magni-hq/zaya-diffusion-engine.

## Casos de uso
- Servicio de generacion de texto de alta concurrencia: en despliegues con 128 peticiones simultaneas en una B200 se obtienen unos 2.372 tokens por segundo adicionales respecto a la configuracion sin drafter, lo que permite atender mas trafico con el mismo hardware.
- Plataformas de razonamiento matematico o cientifico: los datos de entrenamiento incluyen OpenR1-Math-220k, OpenThoughts-114k y OpenScienceReasoning-2, por lo que el drafter esta ajustado a ese tipo de salidas largas y estructuradas.
- Asistentes de programacion y agentes de software: los datasets de trayectorias SWE-agent y SWE-smith, junto con Magicoder-OSS-Instruct-75K, cubren flujos de edicion de codigo y razonamiento multi-paso, escenarios donde la generacion es extensa y se beneficia del batching.
- Integracion de function calling en produccion: hermes-function-calling-v1 y ToolACE forman parte del entrenamiento, de modo que las respuestas con llamadas a herramientas tambien se aceleran.
- Evaluacion comparativa de infraestructura: util para medir el impacto real de la decodificacion especulativa en un motor de difusion antes de invertir en mas GPU.
- Despliegue en modo servidor con vLLM-like batching: al requerir `--batched`, encaja en arquitecturas de servidor que agrupan peticiones, no en inferencia interactiva de un solo usuario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad en la informacion disponible. Los unicos datos de rendimiento son de throughput del motor:

| Escenario | Sin drafter (tokens/s) | Con drafter (tokens/s) |
|---|---|---|
| 128 peticiones, 1x NVIDIA B200 | 26.145 | 28.517 |
| 32 peticiones, 1x NVIDIA B200 | 16.254 | 17.284 |
| 8 peticiones o menos | Sin diferencia apreciable | Sin diferencia apreciable |

Las cifras son medianas de tres ejecuciones sobre los 478 prompts de Zyphra.

## Requisitos de hardware
- VRAM del drafter: el archivo pesa unos 0,4 GB, por lo que el requisito adicional es minimo frente a los pesos del modelo base de 8B.
- VRAM total: depende del modelo ZAYA1.5-8B-Diffusion y de su cuantizacion; no disponible en la informacion proporcionada.
- GPU recomendadas: el rendimiento publicado se midio en una NVIDIA B200; no hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay datos que confirmen su comportamiento en tarjetas consumer; la ganancia solo aparece con lotes grandes, lo que favorece GPU de centro de datos.
- Opciones de despliegue: zaya-diffusion-engine (obligatorio, modo `--batched`); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 28.517 tokens/s a 128 peticiones y 17.284 tokens/s a 32 peticiones en B200; sin datos de latencia por peticion.

## Comparativa con modelos similares
No disponible. No se han proporcionado datos de otros drafters ni de modelos comparables de decodificacion especulativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cynoder/ZAYA1.5-8B-Diffusion-drafter | no disponible | no disponible | 28.517 tokens/s a 128 peticiones (B200) | Apache-2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No es un modelo independiente: sin los pesos de Zyphra/ZAYA1.5-8B-Diffusion y sin zaya-diffusion-engine no puede ejecutarse.
- Solo funciona con la opcion `--batched`; en inferencia interactiva o con lotes pequenos no aporta mejora.
- No se han publicado evaluaciones de calidad ni de sesgo; al no alterar la distribucion, los sesgos y el riesgo de alucinacion son los del modelo base.
- Los idiomas soportados no estan documentados en esta ficha; dependen del modelo base.
- El proyecto no esta afiliado a Zyphra ni a NVIDIA; conviene verificar el soporte y la compatibilidad de versiones del motor antes de usarlo en produccion.
- La licencia Apache-2.0 cubre estos pesos, pero el uso del modelo base queda sujeto a su propia licencia.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Cynoder/ZAYA1.5-8B-Diffusion-drafter
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Motor de inferencia: https://github.com/magni-hq/zaya-diffusion-engine
- Dataset codeforces-cots: https://huggingface.co/datasets/open-r1/codeforces-cots
- Dataset OpenScienceReasoning-2: https://huggingface.co/datasets/nvidia/OpenScienceReasoning-2
- Dataset SWE-agent-trajectories: https://huggingface.co/datasets/nebius/SWE-agent-trajectories
- Dataset tulu-3-sft-personas-instruction-following: https://huggingface.co/datasets/allenai/tulu-3-sft-personas-instruction-following
