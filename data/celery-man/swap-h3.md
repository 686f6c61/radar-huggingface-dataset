# celery-man/swap-h3

## Resumen

swap-h3 es un conjunto de dos adaptadores LoRA para el modelo de generacion de video MiniMax-H3, desarrollados por el usuario celery-man. Su proposito es el intercambio de identidad en video: dado un clip y una imagen de referencia, el sujeto del video adopta la apariencia del sujeto de la imagen manteniendo los movimientos, la sincronizacion labial y el timing del original. Los dos adaptadores cubren casos distintos: `swap_h3_v33.safetensors` realiza un intercambio de sujeto completo (incluido el paso de personas a animales) y `swap_h3_v4s.safetensors` limita el cambio a la cara sobre clips sin preprocesar.

Ambos LoRA se entrenaron desde cero sobre MiniMax H3 ref2va, sin partir de adaptadores existentes, con rango 32. El repo ocupa 0,6 GB y se publica bajo la MiniMax H3 Community License Agreement, una licencia con restricciones territoriales y de consentimiento relevantes para cualquier uso en produccion. El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es un proyecto experimental y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre MiniMax-H3, modelo base de generacion de video |
| Parametros totales | no disponible (el repo ocupa 0,6 GB; no se indica el numero de parametros de los adaptadores) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en generacion de video se especifica una ventana de hasta 73 fotogramas a 24 fps) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community (MiniMax H3 Community License Agreement) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los dos adaptadores son LoRA de rango 32 entrenados desde una LoRA vacia sobre MiniMax H3 ref2va. El archivo `swap_h3_v33.safetensors` corresponde al checkpoint del paso 1.400 del entrenamiento; para `swap_h3_v4s.safetensors` no se indica el numero de pasos. El autor afirma que ambos se entrenaron con datos propios y que no se utilizo ni se fusiono ningun adaptador preexistente como punto de partida.

La diferencia clave entre ambos esta en los datos de entrada. v3.3 se entreno exclusivamente con "guide videos" generados por una herramienta de preprocesado del autor que no se ha publicado; por eso, alimentarlo con un clip original produce resultados pobres. v4s, en cambio, opera directamente sobre el clip sin preprocesar. No se detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de ajuste adicionales como RLHF o DPO.

## Capacidades

- Intercambio de sujeto completo en video (v3.3): sustituye la identidad del interprete por la del sujeto de una imagen de referencia, incluyendo conversiones de personas a animales.
- Intercambio de cara sobre clip original (v4s): modifica unicamente la identidad facial y conserva peinado, ropa, cuerpo, pose, movimientos faciales, iluminacion y fondo.
- Preservacion de movimiento, timing y formas de la boca del video original.
- Generacion de video condicionada por video de referencia y una imagen (entrada multimodal video + imagen).
- Ventana de generacion de hasta 73 fotogramas a 24 fps por pasada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue, al tratarse de un adaptador de generacion de video.

## Casos de uso

- Postproduccion de videoclips musicales: v3.3 esta disenado para planos medios o primerisimos de un interprete de frente a camara, el formato habitual de los videos musicales, y permite sustituir al interprete por otro personaje manteniendo la coreografia y el playback.
- Anonimizacion de caras en material grabado: v4s cambia solo la identidad facial y conserva ropa, cuerpo y fondo, por lo que sirve para sustituir rostros en clips ya rodados sin alterar el resto del plano.
- Prototipado de casting o doblaje visual: permite probar como quedaria un personaje distinto en una escena existente antes de rodar, usando la imagen de referencia como aproximacion de diseno.
- Contenido de talking-head: en planos de una persona hablando a camara, v3.3 transfiere la nueva identidad manteniendo las formas de la boca y el timing del habla original, aunque la sincronizacion labial fina es una debilidad declarada.
- Efectos de transformacion persona-animal: el ejemplo publicado convierte a una bailarina en un golden retriever conservando los movimientos, un caso de uso creativo para piezas cortas de redes sociales.
- Flujos de edicion con MiniMax H3: ambos adaptadores se cargan como LoRA sobre el modelo base ref2va con fuerza 1.0, de modo que pueden integrarse en un pipeline de generacion de video que ya utilice H3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta dos observaciones cualitativas: en 5 planos dificiles donde H3 sin adaptador no cambiaba la cara, v4s logro el intercambio en 2; y v4s sigue el movimiento de labios con menos fidelidad que H3 sin adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo de los adaptadores ocupa 0,6 GB, pero la inferencia requiere cargar el modelo base MiniMax-H3, cuyos requisitos no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; la libreria declarada es `minimax-h3` y el formato de pesos es safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Los adaptadores de intercambio de identidad en video de esta categoria no se han documentado aqui con parametros, contexto, rendimiento ni licencia verificables, por lo que la comparativa queda como no disponible.

## Limitaciones y advertencias

- v3.3 requiere un "guide video" generado por una herramienta de preprocesado que no se ha publicado; hasta que se libere, solo v4s funciona con clips originales.
- v3.3 rinde peor con caras pequenas, lejanas, de perfil o mal iluminadas: la cara puede no cambiar en absoluto.
- v3.3 conserva el contorno del pelo original cuando el interprete tiene pelo largo y mantiene la identidad con menos fiabilidad en interpretes mujeres.
- La sincronizacion fina de boca y parpadeos es debil en v3.3: la identidad se transfiere mejor que el timing exacto.
- v4s no funciona con animales y en una prueba cambio el genero de una bailarina.
- v4s sigue el movimiento de labios con menos precision que H3 sin adaptador.
- Riesgo de alucinacion y sesgos: no documentados por el autor; el modelo puede generar artefactos propios de la generacion de video, pero no se aportan datos.
- Restriccion territorial de la licencia: uso y redistribucion permitidos solo fuera de la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos. Esto impide el uso comercial en Espana.
- Consentimiento: prohibido suplantar a personas reales sin su consentimiento.
- Divulgacion: todo contenido publicado debe etiquetarse como generado por IA.
- Cualquier persona a la que se pasen los archivos queda sujeta a la misma licencia y reglas.
- Proyecto experimental con 0 descargas y 1 like; no hay validacion comunitaria ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/celery-man/swap-h3
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Ejemplo de video (persona a perro): https://huggingface.co/celery-man/swap-h3/resolve/main/examples/dog.mp4
- Ejemplo de video (gato a perro): https://huggingface.co/celery-man/swap-h3/resolve/main/examples/catdog.mp4
- Licencia: https://huggingface.co/celery-man/swap-h3/blob/main/LICENSE
