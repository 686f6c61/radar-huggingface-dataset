# loom-draft/ccore-Inkling-2-Mini-3D-Coder-loom

## Resumen

`loom-draft/ccore-Inkling-2-Mini-3D-Coder-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ccore/Inkling-2-Mini-3D-Coder` (concretamente `gguf/Inkling-2-Mini-3D-Coder-Q4_K_M.gguf`). Lo publica el usuario `loom-draft` y lo genera la herramienta `loom-port`, sin bucle de LLM en el proceso de generacion.

El objetivo del paquete no es un modelo nuevo, sino portar un checkpoint GGUF existente al runtime Loom de ROCm (`hrx-system`) para ejecutarlo sobre GPUs AMD, con foco declarado en Strix Halo (gfx1151, Ryzen AI Max+ 395). Expone una API compatible con `/v1/chat/completions` de estilo OpenAI a traves de `loom-serve` y se puede instalar con Lemonade.

Es relevante ahora por su caracter experimental: la model card lo etiqueta explicitamente como "draft runtime", advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y de que las mediciones de rendimiento y las puertas de correccion para Strix Halo aun no se han vuelto a medir. El repo ocupa 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base GGUF `ccore/Inkling-2-Mini-3D-Coder`; el paquete no la documenta) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite configurado en el preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint incluido) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Plataforma objetivo | AMD Strix Halo (gfx1151), runtime Loom sobre ROCm/hrx-system |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: el paquete Loom solo documenta el proceso de portado, no el diseno de la red. Lo unico que se puede afirmar es que el checkpoint de partida es un GGUF cuantizado en Q4_K_M y que el paquete genera kernels y programas `.loom` a partir de `llm_config.json`, con una comprobacion de integridad sha256 de los ficheros fuente mediante `loom-fetch`.

En cuanto al entrenamiento, la model card no aporta datos sobre tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO). El paquete se genero con `loom-port` en el commit `85a695125d`, compilado contra ROCm/hrx-system en el commit `cffb8e5e85`, con backports del runtime de loom-port. No se menciona ninguna innovacion tecnica de decodificacion especulativa: la tabla de caracteristicas marca la decodificacion especulativa como "no aplicable" en este paquete, y el razonamiento o modo thinking tambien como "no aplicable".

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Concurrencia limitada a una peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento o modo thinking: marcado como "no aplicable".
- Esfuerzo de razonamiento: "no determinado".
- Decodificacion especulativa: "no aplicable".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada o salida de audio: "no aplicable".
- Muestreo (temperatura, top_k, semilla): "no determinado".
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete esta pensado para ejecutar el checkpoint Q4_K_M sobre un Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve` con `--device=amdgpu://` y `--pool_backing=fixed`, lo que permite aprovechar memoria unificada en equipos sin GPU NVIDIA.
- Evaluacion de la pila de software Loom: sirve como banco de pruebas para validar kernels generados, comparar la salida greedy frente a la referencia de llama.cpp y medir la cercania de las probabilidades de siguiente token (puerta `kl`).
- Chat de proposito general con contexto largo: con 40.960 tokens por peticion y 4.096 de salida, admite conversaciones multi-turno y documentos extensos, aunque con una unica peticion concurrente.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/ccore-Inkling-2-Mini-3D-Coder-loom` esta documentado para incorporar el paquete a un servidor local compatible con OpenAI.
- Prototipado de pipelines de codigo: el nombre del checkpoint base sugiere un modelo orientado a codigo, pero el paquete no documenta tool calling ni agentes, por lo que su uso en CI/CD requeriria validar antes esas capacidades.
- Verificacion de conformidad de runtime: las puertas `kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits` y `decision` permiten auditar la fidelidad del portado frente a llama.cpp sobre el mismo GGUF.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT facilita la redistribucion y el uso comercial, sujeto a las condiciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "aun no se han vuelto a medir" y que todas las puertas de correccion aparecen como "not yet re-measured", lo que significa que no hay evidencia registrada de ninguna de ellas.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete no publica el tamano del checkpoint ni el consumo de memoria; solo se indica que el repo ocupa 0,0 GB.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es la plataforma objetivo documentada.
- Compatibilidad con GPU de consumo: no disponible; el runtime es especifico de AMD (amdgpu) y no se mencionan otras GPUs.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecucion documentados: `completion_spin_ns=4294967295` activa la espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` reserva el pool de memoria por adelantado en lugar de crecer de forma elastica.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan compararlo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Runtime en borrador: la model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no re-medidas, por lo que no hay garantia registrada de que la salida coincida con la de llama.cpp.
- Rendimiento sin medir: no hay cifras de latencia ni throughput para Strix Halo.
- Concurrencia de una sola peticion: limita el uso en produccion con varios usuarios simultaneos.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream si la admite.
- Tool calling, esfuerzo de razonamiento y muestreo con estado "no determinado": no se puede asumir su funcionamiento en agentes o pipelines automatizados.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Licencia MIT en el paquete, pero conviene verificar las condiciones del checkpoint base `ccore/Inkling-2-Mini-3D-Coder` antes de un uso comercial.
- Riesgo de alucinacion y sesgos: no disponible; no hay informacion sobre evaluaciones de sesgo ni de fiabilidad.
- Los resultados de busqueda web obtenidos corresponden a productos no relacionados (Loom de grabacion de video y la marca de ropa Loom), por lo que no aportan informacion tecnica sobre este modelo.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ccore-Inkling-2-Mini-3D-Coder-loom
- Modelo base: https://huggingface.co/ccore/Inkling-2-Mini-3D-Coder
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
