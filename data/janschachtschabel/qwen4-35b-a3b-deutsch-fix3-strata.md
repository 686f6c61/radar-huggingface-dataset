# JanSchachtschabel/Qwen4-35B-A3B-Deutsch-Fix3-Strata

## Resumen

Qwen4-35B-A3B Deutsch Fix3 Strata es un paquete de parches de pesos publicado por JanSchachtschabel que fusiona tres adaptadores LoRA de la comunidad en una copia del trunk del modelo base Qwen/Qwen4-35B-A3B, en formato GGUF. El objetivo concreto es reducir las fugas de idioma en respuestas alemanas: caracteres chinos, caracteres cirílicos y palabras en inglés que el modelo base intercala en sus salidas en alemán. El paquete no es un modelo nuevo, sino una receta reproducible de merge más scripts de instalación y resultados de medición.

La relevancia es práctica: Strata, el runtime de inferencia al que se dirige el paquete, no puede cargar LoRA en tiempo de ejecución para Qwen4, de modo que los adaptadores deben integrarse en los pesos. El autor empaqueta el proceso completo (descarga con verificación SHA-256, merge con `--verify`, reconstrucción del pack IQ y generación de una configuración nueva) sin sobrescribir el modelo original del usuario.

El alcance del recuento de parámetros no está verificado y el tamaño del repositorio es de 0,1 GB, correspondiente a los adaptadores y scripts, no a los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen4-35B-A3B; el paquete solo aporta adaptadores LoRA fusionados) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; no se debe inferir del nombre) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuración de contexto se hereda del setup de Strata del usuario) |
| Tipos de cuantizacion | Probado con GSQ-RCO IQ3_S; el pack se reconstruye con `iq_pack.py --compat-bf16` |
| Idiomas soportados | Alemán (de) como idioma objetivo del parche; el modelo base no se declara en esta ficha |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (trunk GGUF + pack IQ; adaptadores LoRA en GGUF) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo desde cero ni documenta el entrenamiento del modelo base. Lo que aporta son tres adaptadores LoRA de la comunidad que se fusionan en una copia del trunk de Qwen4-35B-A3B: un German-Fix de Max77788990 (que también firma el script de merge), un Multilingual-Fix de LPFchan y un langleak-fix de Baguvics, autor asimismo del benchmark langleak-bench. La fusión se realiza con `merge_lora_strata.py`, que admite `--dry-run` para inspeccionar los tensores afectados y `--verify` para validar el resultado.

El detalle técnico relevante es de infraestructura, no de arquitectura del modelo: como Strata no soporta carga de LoRA en caliente para Qwen4, los adaptadores se hornean en los pesos y después se regenera el pack con `iq_pack.py`. El proceso requiere Windows con Strata 0.2.33 o superior (Engine 0.1.83+), Python 3.10+ con `numpy`, unos 18 GB de espacio libre para la copia del trunk y el pack, y no necesita GPU para el merge. Los tres adaptadores suman aproximadamente 102 MB.

## Capacidades

- Generación de texto en alemán con menor tasa de contaminación por caracteres chinos, cirílicos y palabras inglesas, según la medición del propio autor.
- Control de code-switching y de fugas de idioma (language leak) en respuestas en alemán.
- Funcionamiento dentro del runtime Strata con la misma configuración de contexto, KV, MTP, visión y GPUs que la configuración original del usuario.
- Capacidades heredadas del modelo base Qwen4-35B-A3B (razonamiento, código, tool calling, visión, modo thinking): no disponible en la información proporcionada; el paquete no las documenta ni las modifica explícitamente.
- Multilingüismo: el parche está orientado a alemán; no se documenta el comportamiento en otros idiomas.

## Casos de uso

- Asistentes en alemán en producción con Strata: el paquete reduce de forma medible las respuestas con caracteres chinos o cirílicos y palabras inglesas, lo que evita post-procesado o filtros adicionales en la capa de aplicación.
- Despliegue en entornos sin GPU para la fase de preparación: el merge se ejecuta en CPU con Python y `numpy`, por lo que se puede construir el trunk parcheado en una máquina de desarrollo y distribuir el GGUF resultante.
- Pipelines de evaluación de calidad lingüística: el repositorio incluye las respuestas crudas de ambos brazos del benchmark (`results/langfix3/` y `results/iq3s_original/`), lo que permite reproducir la comparativa con `uvx langleak-bench --tier ranked` y comparar configuraciones con los mismos campos de request.
- Sistemas de atención al cliente en alemán sobre hardware limitado: el autor valida el parche con una cuantización IQ3_S, pensada para reducir huella de memoria frente a cuantizaciones mayores.
- Integración en instalaciones existentes de Strata: el instalador `install.bat` genera una configuración nueva y un acceso directo de escritorio sin sobrescribir archivos previos, lo que facilita el despliegue en equipos de un mismo entorno corporativo.
- Auditoría de fugas de idioma en modelos abiertos: los scripts y el manifiesto con hashes permiten verificar qué adaptadores se aplicaron, con qué versiones y con qué resultado medido.

## Benchmarks y rendimiento

Medición del autor con `langleak-bench 0.4.1`, nivel `ranked`, 180 respuestas y 2 semillas, con campos de request idénticos en ambos brazos y thinking desactivado por el benchmark:

| Métrica | Sin parche | Con Deutsch Fix3 |
|---|---:|---:|
| Script-level o roto | 71/180 (32,2–47,0 %) | 4/180 (0,6–5,6 %) |
| Más palabras extranjeras | 98/180 (46,9–61,9 %) | 8/180 (1,9–8,6 %) |
| Thread-Rule | 98/180 | 8/180 |
| Controles de código | 9/10 | 10/10 |
| Controles de nombres | 9/10 | 10/10 |

El autor reporta 90 respuestas menos con fuga, un −91,8 %. Estas cifras son autodeclaradas: el benchmark lo firma uno de los autores de los adaptadores, el detector tiene un recall estimado de ~0,8 y no hay validación independiente en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: no disponible. El autor no publica cifras de VRAM; solo indica que el merge no requiere GPU y que se validó con la cuantización GSQ-RCO IQ3_S.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible.
- Almacenamiento: ~18 GB libres para la copia del trunk y el pack durante la instalación; adaptadores ~102 MB.
- Sistema y runtime: Windows con Strata 0.2.33 o superior (Engine 0.1.83+), CUDA y backends según lo soportado por Strata; Python 3.10+ con `numpy`.
- Opciones de despliegue: Strata (runtime objetivo del paquete). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en fugas de idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Deutsch Fix3 Strata | no disponible (recuento sin verificar) | no disponible | 4/180 script-level, 8/180 con palabras extranjeras (medición del autor) | Apache-2.0 | GGUF para Strata |
| Qwen/Qwen4-35B-A3B (base sin parche) | no disponible | no disponible | 71/180 script-level, 98/180 con palabras extranjeras (misma medición) | Apache-2.0 | Modelo base en Hugging Face |
| Otros parches de language leak para Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos es frente al modelo base sin parche, que es el brazo de control del propio benchmark. No se dispone de comparativas con alternativas de terceros.

## Limitaciones y advertencias

- Las fugas se reducen, pero no desaparecen: el autor indica explícitamente que los leaks pasan a ser raros, no nulos.
- El benchmark es autodeclarado, su detector tiene un recall estimado de ~0,8 y uno de los tres adaptadores lo firma el autor del benchmark; para uso en publicación conviene declararlo.
- No existe un fix oficial de Qwen: se trata de trabajo de comunidad, y el paquete no está respaldado ni por Qwen ni por Strata.
- Dependencia fuerte de un runtime concreto: la instalación documentada es para Windows con Strata 0.2.33+; no hay instrucciones para otros servidores de inferencia.
- El merge modifica los pesos del trunk, por lo que el modelo resultante deja de ser bit a bit el original; el instalador crea copias y configuraciones nuevas para no sobrescribir, pero conviene conservar el trunk original.
- El paquete no documenta sesgos, comportamiento multilingüe fuera del alemán ni degradaciones en tareas distintas de la generación en alemán.
- Licencia Apache-2.0 en el modelo base, los adaptadores y el script de merge, con atribuciones en `NOTICE`; no se indican restricciones adicionales de uso comercial en la información disponible.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para estimar tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JanSchachtschabel/Qwen4-35B-A3B-Deutsch-Fix3-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
