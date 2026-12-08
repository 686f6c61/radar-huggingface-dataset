# darioooooo0o/unispec-byte-horizon-v2

## Resumen

UniSpec v2.0.0, publicado por el usuario darioooooo0o bajo el identificador `unispec-byte-horizon-v2`, es un borrador (drafter) de decodificacion especulativa a nivel de byte, presentado como independiente del tokenizador y sin necesidad de reentrenamiento del modelo objetivo. No es un modelo generativo autonomo: es un componente auxiliar que propone tokens candidatos para que un modelo verificador los acepte o rechace, acelerando la inferencia en vLLM. El artefacto principal declarado es una cabecera `ByteHorizonHeader` de 12,1 millones de parametros (48 MB en FP32, 24 MB en BF16) acompanada de una base PMI congelada de 240 MB.

La propuesta tecnica se apoya en un marco de coordenadas derivado de informacion mutua puntual (PMI) sobre un corpus de 9 dominios y 8 anclas de control, con una proyeccion de 512 dimensiones y escalado Wiener invariante a la ganancia. El autor reporta verificacion en vLLM V1 sobre una RTX 3060 de 12 GB y paridad sin perdidas en cuatro modelos objetivo distintos (Qwen2.5-1.5B-Instruct, Qwen3.5-4B cuantizado w4a16, LFM3-1.7B y Llama-3.2-3B-Instruct).

Su relevancia es acotada pero concreta: si las cifras declaradas se sostienen, ofrece un mecanismo de aceleracion de decodificacion que no exige reentrenar el modelo base ni adaptarse a su tokenizador, algo poco habitual en los esquemas de decodificacion especulativa clasicos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano total es de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabecera de decodificacion especulativa a nivel de byte (`ByteHorizonHeader`) sobre marco de coordenadas PMI congelado; no es un transformer generativo completo |
| Parametros totales | 12,1 M en la cabecera; backbone Stage-0 declarado de 5,0 B bytes; base PMI de 16.384 x 512 en float64 (240 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (48 MB) y BF16 (24 MB) para la cabecera; el artefacto se distribuye en safetensors |
| Idiomas soportados | No disponible (el diseno es agnostico al tokenizador y opera sobre bytes UTF-8) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`byte_horizon_v2.safetensors`, `prefix_cone_pmi.safetensors`) mas `anchors.json` y `pmi_meta.json` |

## Arquitectura y entrenamiento

El componente central es una cabecera ligera que opera sobre representaciones de byte en lugar de tokens, lo que explica la pretension de agnosticismo respecto al tokenizador del modelo verificador. El autor describe un backbone Stage-0 de 5,0 B bytes y adaptadores Stage-1 `h_tilde` entrenados para dos modelos concretos (Qwen2.5-3B y Qwen3-4B) con regularizacion `wd=0.25` y escalado Wiener (`wiener_r2_scaling=True`). La base PMI congelada se construye sobre 16.384 anclas de prefijo UTF-8 mas etiquetas de control, con una proyeccion de 512 dimensiones que retiene el 87,61% de la varianza en las 512 componentes principales.

El entrenamiento declarado no incluye RLHF ni DPO: se trata de un ajuste supervisado sobre objetivos de prediccion de bytes. La innovacion destacable es el escalado Stage-0, que el autor reporta como estrictamente monotono al aumentar el volumen de datos (de 250 M a 5 B bytes, con error `zero_h` medio pasando de 1,1670 a 1,2901, una mejora de +0,1231). Tambien se menciona un mecanismo de autoajuste de `K=0` para arquitecturas de convolucion corta como LFM3. No se detalla la composicion exacta del corpus de 9 dominios ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa en vLLM V1, con verificacion posterior por el modelo objetivo.
- Funcionamiento sobre bytes UTF-8, lo que permite operar con modelos de tokenizadores distintos sin reentrenamiento.
- Compatibilidad declarada con arquitecturas densas GQA (Qwen2.5, Llama-3.2), GDN cuantizado w4a16 (Qwen3.5-4B) y convolucion corta (LFM3-1.7B).
- Aceleracion declarada en dominios de codigo (`swe_code`, 1,73x frente a autoregresivo con B=1) y en texto CJK (1,22x), con paridad en prosa y en cadenas de razonamiento con herramientas.
- Soporte de lotes mayores (B=8, B=16) con paridad exacta respecto a la decodificacion autoregresiva (8/8 y 16/16 sin perdidas).
- No se declaran capacidades de vision, audio, tool calling nativo ni modo de razonamiento: es un componente de infraestructura, no un modelo de proposito general.

## Casos de uso

- Aceleracion de servidores de codigo en produccion: integrado en vLLM con `--speculative-config`, el drafter puede reducir la latencia de generacion en dominios tipo `swe_code`, donde el autor reporta 152,84 tok/s frente a 88,31 tok/s del modelo autoregresivo con B=1.
- Despliegue multi-modelo con un unico drafter: al ser agnostico al tokenizador, permite servir simultaneamente Qwen2.5, Llama-3.2 y LFM3 con el mismo artefacto, simplificando la operacion de una plataforma de inferencia.
- Optimizacion de costes en GPU de gama media: con 24 MB en BF16 y verificado en una RTX 3060 de 12 GB, es viable en nodos de inferencia modestos sin sacrificar el modelo objetivo.
- Servicio de texto en chino, japones y coreano: el dominio `cjk` muestra 1,22x de aceleracion con B=1, util para aplicaciones de traduccion o atencion al cliente en esos idiomas.
- Procesamiento por lotes de gran volumen: con B=8 y B=16 el sistema mantiene paridad exacta, lo que lo hace apto para pipelines offline donde prima la fidelidad sobre la ganancia de velocidad.
- Investigacion en decodificacion especulativa: sirve como banco de pruebas reproducible para comparar metodos de borrador byte-level frente a esquemas clasicos basados en tokens.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (RTX 3060 12 GB, vLLM V1, modelo objetivo Qwen2.5-1.5B-Instruct):

| Escenario | Dominio | Throughput UniSpec | Throughput AR | Ratio |
|---|---|---|---|---|
| B=1 | swe_code | 152,84 tok/s | 88,31 tok/s | 1,73x |
| B=1 | cjk | No disponible | No disponible | 1,22x |
| B=1 | cot_tools | No disponible | No disponible | 1,04x |
| B=1 | prose | No disponible | No disponible | 1,02x |
| B=8 | 4 dominios | No disponible | No disponible | 0,99x-1,04x |
| B=16 | 4 dominios | No disponible | No disponible | 0,99x-1,00x |

Escalado Stage-0 (error `zero_h` medio, 3 objetivos x 4 dominios): 1,1670 (250 M bytes) → 1,1920 → 1,2185 → 1,2561 → 1,2682 → 1,2831 → 1,2901 (5 B bytes).

Auditoria de paridad en 4 laboratorios: 32/32 sin perdidas, diferencia maxima <= 0,125 (1 ULP BF16). No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) porque el artefacto no es un modelo generativo evaluable de forma independiente.

## Requisitos de hardware

- VRAM para la cabecera: 24 MB en BF16 o 48 MB en FP32, mas 240 MB de la base PMI congelada; el consumo dominante es el del modelo objetivo.
- GPU verificada: RTX 3060 de 12 GB. Por el perfil de memoria, deberia caber en cualquier GPU consumer con 8 GB o mas, aunque no se han publicado pruebas en otras tarjetas.
- GPU de datacenter (A100, H100) no verificadas explicitamente; el autor solo reporta pruebas en consumer.
- Despliegue: vLLM V1 con `--speculative-config '{"method": "unispec", "num_speculative_tokens": 4}'`, sin parches al codigo upstream.
- Latencia y throughput: ver tabla de benchmarks; la ganancia es dependiente del dominio y se diluye en lotes grandes.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniSpec v2.0.0 (este) | Drafter byte-level especulativo | 12,1 M + 240 MB PMI | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| EAGLE / EAGLE-2 | Drafter especulativo basado en tokens | No disponible | No disponible | Variable | Comunidad, ampliamente adoptado |
| Medusa | Cabeceras especulativas sobre el modelo base | No disponible | No disponible | Variable | Comunidad |
| Lookahead decoding | Decodificacion especulativa sin drafter | No aplica | No disponible | No disponible | Implementaciones en vLLM y otros |

No se dispone de datos publicados que permitan una comparacion cuantitativa directa con EAGLE, Medusa o Lookahead en el mismo hardware y dominios; la comparativa se limita a la categoria y al enfoque arquitectonico.

## Limitaciones y advertencias

- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion independiente de las cifras declaradas.
- No es un modelo de proposito general: no genera texto de forma autonoma ni admite evaluacion en benchmarks estandar.
- La aceleracion es fuertemente dependiente del dominio: 1,73x en codigo pero solo 1,02x en prosa y 0,99x en lotes grandes, donde puede no aportar ganancia.
- Solo se ha verificado en una RTX 3060 de 12 GB y con vLLM V1; no hay datos de latencia en A100, H100 ni en otros backends (llama.cpp, TGI, Ollama).
- El autor declara compatibilidad con cuatro modelos objetivo, pero no se detalla el comportamiento con tokenizadores o arquitecturas no listadas.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero si de aceptacion incorrecta de candidatos: la verificacion depende del modelo objetivo y de la implementacion de vLLM.
- Licencia Apache 2.0 permite uso comercial, pero al ser un componente auxiliar conviene revisar la licencia del modelo objetivo y de vLLM en produccion.
- No se documentan sesgos, composicion del corpus de 9 dominios ni procedencia de los datos de entrenamiento, lo que dificulta una auditoria de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/darioooooo0o/unispec-byte-horizon-v2
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
