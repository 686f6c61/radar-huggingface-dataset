# alastandy/Texture-Loom

## Resumen

Texture-Loom es una coleccion de modelos de generacion y estimacion de texturas PBR publicada por el usuario alastandy en Hugging Face. No es un unico modelo de lenguaje, sino un registro de exportaciones Core ML que incluye 6 generadores de textura difusa y 32 modelos de mapas de material repartidos en 11 categorias, segun el manifiesto publicado en el repositorio. La inferencia se ejecuta de forma local en macOS mediante Apple Core ML y el ejemplo en Swift distribuido por el autor.

El proposito del proyecto es doble: sintetizar texturas difusas cuadradas a partir de una semilla y un numero de pasos, o bien convertir una imagen difusa existente en mapas de profundidad, normales y rugosidad para renderizado. Cada generador esta especializado en una categoria de material concreta (madera, ladrillo, particulas finas). El repositorio mide 2,2 GB y los pesos se empaquetan como .mlmodel y safetensors.

Su relevancia actual es practica: ofrece un pipeline offline de generacion de materiales PBR sin dependencia de servicios alojados de inferencia, algo util para artistas tecnicos y desarrolladores de herramientas de render sobre hardware Apple. El autor lo declara explicitamente como trabajo en curso (work in progress) y recomienda revisar costuras, escala, iluminacion y relieve en el renderizador antes de usar los resultados en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible a nivel de modelo; el ejemplo menciona Flow U-Net 2.4 (single-stage RGB) para generadores y mapas, y una variante compact-naf-v1/v2 en algunos mapas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no aplica; modelos de imagen, no de lenguaje |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modalidad imagen) |
| Licencia | no disponible |
| Formato de pesos | Core ML (.mlmodel) y safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura de red interna de los modelos, salvo que el ejemplo de inferencia para "Flower Diffuse" y el mapa de profundidad correspondiente habla de exportaciones "Flow U-Net 2.4" en una unica etapa RGB. La generacion de textura difusa es iterativa: el parametro final del comando indica el numero de pasos (se sugiere 2 para una comprobacion rapida y 32 para una primera revision visual). Los modelos de mapas de material, segun la tabla de cobertura, emplean la variante compact-naf-v1, y el caso de normal de ladrillo usa compact-naf-v2.

No se publica informacion sobre volumen de entrenamiento (tokens o imagenes), composicion del dataset ni uso de metodos como RLHF o DPO, que no aplican a modelos de imagen. Los datos de entrenamiento disponibles son cualitativos: el numero de materiales fuente por generador va de 1 a 20, con un numero de "updates" (posiblemente iteraciones de entrenamiento) entre 3.000 y 40.000. El autor advierte que las ejecuciones con un unico material tienen una variabilidad especialmente limitada, y que una exportacion publicada es candidata a revision visual, no resultado listo para produccion.

## Capacidades

- Generacion de textura difusa cuadrada (1.024 x 1.024 px, PNG sRGB) a partir de una semilla de ruido y un numero de pasos configurable.
- Conversion de una imagen difusa opaca de 1.024 x 1.024 en mapas de material: profundidad, normales y rugosidad.
- Especializacion por categoria de material: 6 generadores difusos (Solid Wood, Wood Light, Red Brick, Flower Diffuse, Dirt, Snow) y 32 modelos de mapas en 11 categorias (Bricks, Cement Concrete Pavement, Drywall, Fabric, Ground, Leather, Medium Particles, Small Particles y otras).
- Cobertura completa de los tres mapas (depth, normal, roughness) en 10 de las 11 categorias.
- Ejecucion local en macOS mediante Core ML sin dependencias en tiempo de ejecucion en el ejemplo Swift.
- Salida de precision flotante en los modelos de mapas (el ejemplo escribe vistas previas clampadas a 8 bits; el autor recomienda conservar la salida flotante para produccion).
- No soporta texto-a-imagen en un unico pipeline: el control es por semilla y pasos, no por prompt textual.
- No ofrece tool calling, agentes, razonamiento multi-paso ni multilingue, al no ser un modelo de lenguaje.

## Casos de uso

- Generacion de texturizado base para entornos 3D: usar Solid Wood o Red Brick para producir una textura difusa 1K a partir de una semilla y luego derivar profundidad, normales y rugosidad con los modelos de mapas, obteniendo un material PBR completo sin pasar por un servicio alojado.
- Prototipado rapido de materiales en herramientas internas: incorporar el ejemplo Swift (loom.swift) a un script de macOS para que artistas generen variantes de superficie a partir de semillas distintas en segundos y evaluen las candidatas en el renderizador.
- Integracion en pipelines offline de CI para arte: ejecutar la generacion y la derivacion de mapas como pasos deterministas (semilla fija) en un Mac de compilacion, produciendo artefactos reproducibles sin conexion.
- Conversion de texturas existentes en mapas de relieve: dados PNG difusos propios de 1.024 x 1.024, aplicar los modelos compact-naf de profundidad, normales y rugosidad para completar el set PBR de un asset ya existente.
- Materiales de particulas finas para escenas de gran formato: Flower Diffuse, Dirt o Snow aportan variacion de superficie para terrenos y polvos desplazados; al ser un solo material de fuente, la variabilidad es baja y conviene complementarla con ajustes en el renderizador.
- Evaluacion comparativa de exportaciones candidatas: el mantenedor puede publicar cada version como carpeta independiente y revisar en el renderizador costuras, escala y relieve antes de fijarla, usando el repositorio como registro de candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta metricas cuantitativas de calidad de imagen (FID, PSNR, SSIM u otras) ni comparativas frente a otros modelos de texturas.

## Requisitos de hardware

- Plataforma: macOS con Apple Core ML y Xcode Command Line Tools. No se documenta soporte en Linux ni Windows.
- Memoria unificada: el autor indica que el generador Flow a 1K puede usar decenas de GB durante la inferencia y recomienda reservar una cantidad amplia de memoria unificada; el valor exacto depende del modelo y no se detalla.
- Capacidad de generacion difusa en Mac: modelos de 32 pasos para revision visual; 2 pasos para comprobacion de conexion.
- Formatos: pesos .mlmodel y safetensors; tamano total del repositorio 2,2 GB.
- Opciones de despliegue: Core ML en local via el ejemplo Swift o integracion propia; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ni procedimientos de servido HTTP.
- Latencia y throughput estimados: no disponibles.
- GPU no Apple: no se ofrecen recomendaciones de A100, H100 ni RTX 4090; el proyecto esta orientado a chips Apple.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Texture-Loom (alastandy) | Generadores de textura y mapas PBR Core ML | Repo de 2,2 GB, parametros no disponibles | No aplica | No disponible | No disponible | Hugging Face, ejecucion local macOS |
| Material Diffusion / modelos de textura 3D | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros modelos de profundidad/normales | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible | no disponible |

En la informacion proporcionada no se incluyen modelos comparables concretos, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Estado experimental: el propio autor lo marca como trabajo en curso y considera cada exportacion una candidata a revision visual; hay que comprobar costuras, escala, iluminacion y relieve en el renderizador antes de produccion.
- Variedad limitada: los generadores entrenados con un solo material (Wood Light, Flower Diffuse, Dirt) tienen una variabilidad especialmente baja; incluso Solid Wood, con 20 materiales, es un rango acotado.
- Cobertura incompleta: 10 de 11 categorias tienen los tres mapas; una categoria carece de alguno, y un guion en la tabla indica salida no disponible.
- Sin prompt textual: no existe un pipeline unico de texto a imagen ni inferencia alojada; el control se reduce a semilla y pasos.
- Contratos de entrada especificos: el ejemplo solo maneja Flow U-Net 2.4 de una etapa y exportaciones de mapas 1K; otras arquitecturas requieren su propio muestreador o contrato de entrada.
- Previews en 8 bits: el ejemplo escribe vistas previas clampadas; para trabajo de produccion hay que conservar los flotantes, algo que puede no ser evidente para usuarios nuevos.
- Consumo de memoria elevado: el generador 1K puede emplear decenas de GB de memoria unificada, lo que excluye Mac con memoria limitada.
- Licencia no declarada: no se especifica licencia en la informacion disponible, por lo que el uso comercial no puede darse por permitido sin consultar al autor.
- Riesgo de sesgo y alucinacion: no aplica en el sentido de modelos de lenguaje; el riesgo equivalente es la generacion de texturas plausibles pero incorrectas para la superficie buscada.
- Accesibilidad: no hay metricas de calidad ni evaluacion comparativa publicadas que permitan priorizar unas exportaciones sobre otras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alastandy/Texture-Loom
- Manifiesto del registro: https://huggingface.co/alastandy/Texture-Loom/blob/main/manifest.json
- Ejemplo Swift de inferencia: https://huggingface.co/alastandy/Texture-Loom/blob/main/examples/loom.swift
- Imagen de ejemplo (Flower Diffuse, seed 42): https://huggingface.co/alastandy/Texture-Loom/resolve/11b39937dee27b52d92025fd6a66e0661d5d5816/examples/flower-seed42.png
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Documentacion de Solid Wood: https://huggingface.co/alastandy/Texture-Loom/blob/main/diffuse/wood/solid-wood/c501a55c-77d6-4ad4-b501-449107b4ac0d/README.md
- Documentacion de Flower Diffuse: https://huggingface.co/alastandy/Texture-Loom/blob/main/diffuse/small-particles/flower-diffuse/c73e707a-78b4-4bef-96e2-fe0210e23b11/README.md
- Modelo de profundidad de Small Particles: https://huggingface.co/alastandy/Texture-Loom/blob/main/maps/small-particles/depth/3d8b6a67-9bcd-42b7-95e3-645c196b9c55/model.mlmodel
